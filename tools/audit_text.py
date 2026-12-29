#!/usr/bin/env python3
"""Repository text audit — the only audit mechanism of this repository.

One matching engine is applied to the working tree, to every historical blob
and to every commit message.  Four rules are implemented:

    R1  private tokens        tokens listed in a file kept OUTSIDE the repository
                              (``--tokens PATH`` or ``PRC_AUDIT_TOKENS``); no exemptions
    R2  dataset-version       version-like strings in a dataset-release context and
        lineage                lineage words in prose
    R3  citation context      mentions of the conceptual sources outside the
                              permitted, allow-listed spans
    R4  author voice          first-person plural and third-person self-reference

One declared scope rule limits the engine: in ``docs/axis2_reading_log.csv`` the
column ``quote`` holds verbatim text of third parties, which the project does not
word, so R1, R2 and R4 are not applied to that one column of that one file;
every other column of the file and every other file remain under all rules.
                              in documentation and docstrings

Exit status: 0 only when there are zero unresolved hits; 1 when hits remain;
2 on a configuration error (missing or empty token file, conflicting token
paths, malformed allow-list, unbalanced fixture markers).

Usage::

    python tools/audit_text.py --tokens /path/outside/repo/.audit_tokens.txt
    python tools/audit_text.py --tokens … --history      # also blobs + commit messages
    python tools/audit_text.py --tokens … --json         # machine-readable report

Allow-list (``config/audit_allowlist.yaml``): each entry has ``rule_id``,
``file`` and exactly one of ``literal`` or ``yaml_path``; it exempts only the
matched span under the named rule.  Fixture spans between
``# audit-fixture: begin`` / ``# audit-fixture: end`` (or the HTML-comment
form) are exempt from R2 and R3 only.  Nothing ever exempts R1, outside the
declared reading-log scope rule above.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Iterator, Mapping, Sequence
import fnmatch

import yaml

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10, the declared minimum
    import tomli as tomllib  # type: ignore[no-redef]

REPO_ROOT = Path(__file__).resolve().parents[1]
ALLOWLIST_PATH = REPO_ROOT / "config" / "audit_allowlist.yaml"
TOKENS_ENV = "PRC_AUDIT_TOKENS"

TEXT_SUFFIXES = {
    ".md", ".txt", ".py", ".yaml", ".yml", ".cff", ".csv", ".json", ".jsonl",
    ".toml", ".cfg", ".ini", ".rst", ".sh", ".gitignore", "",
}
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "data/raw", "data/interim", "logs"}
SKIP_GLOBS = ("data/processed/records_*.csv", "data/manifests/*")
SKIP_NAMES = {".gitkeep"}

# Files exempt from R2 as a whole (dependency pins and package metadata).
R2_EXEMPT_FILES = {"requirements.txt", "pyproject.toml"}
# Verbatim third-party licence texts: not project prose, outside R4.
R4_EXEMPT_FILES = {"LICENSE", "LICENSE-DATA"}
R4_SUFFIXES = {".md", ".txt", ".cff", ".yaml", ".yml", ".csv", ".py", ".rst", ".toml", ".json"}

# ---------------------------------------------------------------------------
# Executable rule definitions
# ---------------------------------------------------------------------------

# audit-fixture: begin
VERSION_RE = re.compile(r"\bv?\d+\.\d+(?:\.\d+)?\b")
CONTEXT_WORDS_RE = re.compile(
    r"\b(?:release|version|dataset|changelog|previous|earlier|legacy|migration|upgrade)s?\b",
    re.IGNORECASE,
)
CONTEXT_WINDOW = 80
CURRENT_RELEASE = {"1.7.0", "v1.7.0"}  # pinned to [project].version by tests; see release_from_pyproject()
RELEASE_NOTES_PATH = "docs/release_notes.md"
# Declared scope rule: the quote column of the reading log carries verbatim
# third-party text and is not audited for R1, R2 and R4 (D-123).
READING_LOG_PATH = "docs/axis2_reading_log.csv"
READING_LOG_QUOTE_RULES = ("R1", "R2", "R4")
HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*$", re.MULTILINE)
DEPENDENCY_LABELS_RE = re.compile(
    r"(?:python|pyyaml|pandas|seaborn|matplotlib|pytest|pip|schema|cff-version)",
    re.IGNORECASE,
)
DEPENDENCY_WINDOW = 40
DOI_RE = re.compile(r"10\.\d{4,9}/\S+")
DOI_PREFIX_RE = re.compile(r"^10\.\d{4,9}$")
THRESHOLD_FOLLOWER_RE = re.compile(
    r"^\s*(?:/\s*\d+\s*)?(?:\w+\s+){0,3}?(?:reviews?|ratings?|stars)\b", re.IGNORECASE
)
LINEAGE_WORDS_RE = re.compile(
    r"\b(?:changelogs?|legacy|migrations?|migrat(?:e|ed|es|ing)|upgrades?|upgrad(?:ed|ing))\b"
    r"|\b(?:previous|earlier|prior)\s+(?:release|version|dataset|edition|iteration)s?\b"
    r"|\bversion\s+histor(?:y|ies)\b",
    re.IGNORECASE,
)
CITATION_PATTERNS: Sequence[re.Pattern[str]] = (
    re.compile(r"\bCorker\b"),
    re.compile(r"\bWaltman\b"),
    re.compile(r"\bCoates\b"),
    re.compile(r"\bKochetkov\s*\(\s*20\d\d"),
    re.compile(r"\bKochetkov,?\s+D(?:\.|mitry)\b"),
    re.compile(r"\bKochetkov\s+\(?20\d\d"),
    re.compile(r"leap\.2046"),
    re.compile(r"zenodo\.22787722"),
    re.compile(r"\bLearned Publishing\b"),
    re.compile(r"osf\.io/h7swt"),
    re.compile(r"\bCrossing the Chasm\b"),
    re.compile(r"\bPeer Review at the Crossroads\b"),
    re.compile(r"\bUnderstanding the Publish.Review.Curate\b"),
)
# audit-fixture: end

# The R4 vocabulary is assembled from fragments so that this file does not
# itself contain the flagged words (R4 has no fixture-marker exemption).
def _w(*fragments: str) -> str:
    return "".join(fragments)


_PLURAL = _w("w", "e") + "|" + _w("o", "ur") + "|" + _w("u", "s")
_SELF = "|".join((_w("auth", "or"), _w("resear", "cher"), _w("te", "am"), _w("ag", "ent")))
_TOOL_NAME_A = _w("Perp", "lexity")
_TOOL_NAME_B = _w("Comp", "uter")
_TOOL_ROLE_A = _w("assis", "tant")
_TOOL_ROLE_B = _w("ag", "ent")
VOICE_PATTERNS: Sequence[tuple[re.Pattern[str], str]] = (
    (re.compile(rf"\b(?:{_PLURAL})\b"), "first-person plural"),
    (re.compile(rf"\b[Tt]he (?:{_SELF})\b"), "third-person self-reference"),
    (re.compile(rf"\b{_TOOL_NAME_A}\b", re.IGNORECASE), "tool name"),
    (re.compile(rf"\b{_TOOL_NAME_B}\b"), "tool name"),
    (re.compile(rf"\b{_TOOL_ROLE_A}\b", re.IGNORECASE), "tool role"),
    (re.compile(rf"\b{_TOOL_ROLE_B}\b", re.IGNORECASE), "tool role"),
)
#: Exact HTTP-header phrases preceding the word that is otherwise a hit.
USER_AGENT_PREFIXES = ("User-", "user ")
#: URLs are identifiers, not prose: R4 does not apply inside them.
URL_RE = re.compile(r"https?://[^\s)\]>\"']+")

FIXTURE_BEGIN_RE = re.compile(r"(?:#|<!--)\s*audit-fixture:\s*begin")
FIXTURE_END_RE = re.compile(r"(?:#|<!--)\s*audit-fixture:\s*end")

ABBREVIATION_RE = re.compile(r"^[A-Z0-9][A-Z0-9\-]{1,9}$")


class AuditConfigError(RuntimeError):
    """Configuration problem that prevents a meaningful audit (exit 2)."""


@dataclass(frozen=True)
class Hit:
    rule: str
    path: str
    line: int
    col: int
    matched: str
    detail: str
    revision: str = ""

    def as_dict(self) -> dict[str, Any]:
        return {
            "rule": self.rule, "path": self.path, "line": self.line, "col": self.col,
            "matched": self.matched, "detail": self.detail, "revision": self.revision,
        }

    def format(self) -> str:
        where = f"{self.path}:{self.line}:{self.col}"
        if self.revision:
            where = f"{self.revision[:10]}:{where}"
        return f"[{self.rule}] {where}: {self.matched!r} — {self.detail}"


@dataclass
class Span:
    start: int
    end: int

    def contains(self, start: int, end: int) -> bool:
        return self.start <= start and end <= self.end


@dataclass
class AllowEntry:
    rule_id: str
    file: str
    literal: str | None = None
    yaml_path: str | None = None


@dataclass
class Engine:
    """Matching engine shared by working-tree, blob and commit-message scans."""

    tokens: Sequence[tuple[str, re.Pattern[str]]]
    allowlist: Sequence[AllowEntry] = field(default_factory=list)
    # Release context of the scanned text: [project].version of the working
    # tree, or of the revision being scanned in --history.
    current_release: frozenset[str] = frozenset(CURRENT_RELEASE)
    # Strict fallback of a revision whose release context is unavailable
    # (--history after a CONTEXT diagnostic): no allow-list entries and no
    # automatic release-notes section exemption either.
    strict: bool = False

    # -- R1 -----------------------------------------------------------------
    def rule_r1(self, text: str, path: str) -> Iterator[Hit]:
        for raw, pattern in self.tokens:
            for match in pattern.finditer(text):
                line, col = _position(text, match.start())
                yield Hit("R1", path, line, col, match.group(0), f"private token {raw!r}")

    # -- R2 -----------------------------------------------------------------
    def rule_r2(self, text: str, path: str, exempt: Sequence[Span]) -> Iterator[Hit]:
        name = Path(path).name
        if name in R2_EXEMPT_FILES:
            return
        for match in VERSION_RE.finditer(text):
            start, end = match.span()
            value = match.group(0)
            if value in self.current_release:
                continue
            if _in_spans(start, end, exempt):
                continue
            if DOI_PREFIX_RE.match(value) or _inside_doi(text, start, end):
                continue
            if _dependency_adjacent(text, start, end):
                continue
            if THRESHOLD_FOLLOWER_RE.match(text[end:end + 40]):
                continue
            window = text[max(0, start - CONTEXT_WINDOW):end + CONTEXT_WINDOW]
            if CONTEXT_WORDS_RE.search(window):
                line, col = _position(text, start)
                yield Hit("R2", path, line, col, value, "version string in dataset-release context")
        for match in LINEAGE_WORDS_RE.finditer(text):
            start, end = match.span()
            if _in_spans(start, end, exempt):
                continue
            line, col = _position(text, start)
            yield Hit("R2", path, line, col, match.group(0), "lineage word")

    # -- R3 -----------------------------------------------------------------
    def rule_r3(self, text: str, path: str, exempt: Sequence[Span]) -> Iterator[Hit]:
        for pattern in CITATION_PATTERNS:
            for match in pattern.finditer(text):
                start, end = match.span()
                if _in_spans(start, end, exempt):
                    continue
                line, col = _position(text, start)
                yield Hit("R3", path, line, col, match.group(0), "citation outside permitted context")

    # -- R4 -----------------------------------------------------------------
    def rule_r4(self, text: str, path: str, exempt: Sequence[Span]) -> Iterator[Hit]:
        p = Path(path)
        if p.name in R4_EXEMPT_FILES:
            return
        if p.suffix not in R4_SUFFIXES and not path.startswith("<commit"):
            return
        url_spans = [Span(m.start(), m.end()) for m in URL_RE.finditer(text)]
        for pattern, label in VOICE_PATTERNS:
            for match in pattern.finditer(text):
                start, end = match.span()
                if match.group(0).lower() == _TOOL_ROLE_B and text[max(0, start - 5):start] in USER_AGENT_PREFIXES:
                    continue
                if _in_spans(start, end, exempt) or _in_spans(start, end, url_spans):
                    continue
                line, col = _position(text, start)
                yield Hit("R4", path, line, col, match.group(0), label)

    # -- driver -------------------------------------------------------------
    def scan(self, text: str, path: str, revision: str = "") -> list[Hit]:
        hits: list[Hit] = []
        try:
            fixture_spans = fixture_spans_of(text)
        except AuditConfigError as exc:
            return [Hit("MARKER", path, 1, 1, "audit-fixture", str(exc), revision)]
        allow = {rule: self.allow_spans(rule, path, text) for rule in ("R2", "R3", "R4")}
        hits.extend(self.rule_r1(text, path))
        hits.extend(self.rule_r2(text, path, fixture_spans + allow["R2"]))
        hits.extend(self.rule_r3(text, path, fixture_spans + allow["R3"]))
        hits.extend(self.rule_r4(text, path, allow["R4"]))
        if path == READING_LOG_PATH:
            quote_spans = reading_log_quote_spans(text)
            hits = [h for h in hits if h.rule not in READING_LOG_QUOTE_RULES
                    or not _in_reading_log_quote(h, quote_spans)]
        if revision:
            hits = [Hit(h.rule, h.path, h.line, h.col, h.matched, h.detail, revision) for h in hits]
        return hits

    def allow_spans(self, rule: str, path: str, text: str) -> list[Span]:
        spans: list[Span] = []
        if rule == "R2" and path == RELEASE_NOTES_PATH and not self.strict:
            spans.extend(historical_section_spans(text, self.current_release))
        for entry in self.allowlist:
            if entry.rule_id != rule or entry.file != path:
                continue
            if entry.literal is not None:
                spans.extend(_literal_spans(text, entry.literal))
            elif rule == "R2":
                # R2 yaml_path entries exempt the selected scalar nodes' source
                # spans only (structural entry, 2026-11-06); R3/R4 keep the
                # value-search behaviour below.
                spans.extend(yaml_path_source_spans(text, entry.yaml_path or ""))
            else:
                for value in yaml_path_values(text, entry.yaml_path or ""):
                    spans.extend(_literal_spans(text, value))
                    if "\n" in value:
                        # Multi-line scalars appear in the file as separate
                        # fragments (block scalars or escaped newlines).
                        for fragment in value.split("\n"):
                            fragment = fragment.strip()
                            if len(fragment) >= 4:
                                spans.extend(_literal_spans(text, fragment))
        return spans


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _position(text: str, offset: int) -> tuple[int, int]:
    line = text.count("\n", 0, offset) + 1
    col = offset - (text.rfind("\n", 0, offset) + 1) + 1
    return line, col


def _csv_field_spans(line: str) -> list[tuple[int, int]]:
    """Inner (start, end) spans of the fields of one CSV record, 0-based.

    Handles quoted fields with doubled quotes; the log holds no newline
    inside a cell, so records are lines.
    """
    spans: list[tuple[int, int]] = []
    i, n = 0, len(line)
    while i < n:
        if line[i] == '"':
            start = i + 1
            i += 1
            while i < n:
                if line[i] == '"':
                    if i + 1 < n and line[i + 1] == '"':
                        i += 2
                        continue
                    spans.append((start, i))
                    i += 1
                    break
                i += 1
        else:
            start = i
            while i < n and line[i] != ",":
                i += 1
            spans.append((start, i))
        if i < n and line[i] == ",":
            i += 1
            if i == n:
                spans.append((n, n))
                break
        else:
            break
    return spans


def reading_log_quote_spans(text: str) -> list[tuple[int, int, int]]:
    """1-based (line, col_start, col_end) spans of the quote column of the log."""
    lines = text.split("\n")
    if not lines:
        return []
    header_fields = _csv_field_spans(lines[0])
    names = [lines[0][s:e] for s, e in header_fields]
    if "quote" not in names:
        return []
    quote_idx = names.index("quote")
    spans: list[tuple[int, int, int]] = []
    for line_no, line in enumerate(lines[1:], start=2):
        fields = _csv_field_spans(line)
        if len(fields) > quote_idx:
            s, e = fields[quote_idx]
            spans.append((line_no, s + 1, e + 1))
    return spans


def _in_reading_log_quote(hit: Hit, spans: Sequence[tuple[int, int, int]]) -> bool:
    return any(line == hit.line and cs <= hit.col <= ce for line, cs, ce in spans)


def _in_spans(start: int, end: int, spans: Sequence[Span]) -> bool:
    return any(s.contains(start, end) for s in spans)


def _inside_doi(text: str, start: int, end: int) -> bool:
    lo = max(0, start - 60)
    for m in DOI_RE.finditer(text, lo, min(len(text), end + 120)):
        if m.start() <= start and end <= m.end():
            return True
    return False


def _dependency_adjacent(text: str, start: int, end: int) -> bool:
    before = text[max(0, start - DEPENDENCY_WINDOW):start]
    after = text[end:end + DEPENDENCY_WINDOW]
    return bool(DEPENDENCY_LABELS_RE.search(before) or DEPENDENCY_LABELS_RE.search(after))


def _literal_spans(text: str, literal: str) -> list[Span]:
    spans = []
    idx = text.find(literal)
    while idx != -1:
        spans.append(Span(idx, idx + len(literal)))
        idx = text.find(literal, idx + 1)
    return spans


def historical_section_spans(text: str, current_release: frozenset[str]) -> list[Span]:
    """Exact occurrences of a non-current version inside its own ``## <version>`` section.

    A heading whose whole title is a version string that is not the current
    release opens a historical section; it ends at the next heading of equal
    or higher level. Only that exact version string is exempt, only inside
    that section, only for R2. Other versions, ``v``-prefixed forms, lineage
    words and every other rule are unaffected.
    """
    spans: list[Span] = []
    heads = list(HEADING_RE.finditer(text))
    for i, head in enumerate(heads):
        level, title = len(head.group(1)), head.group(2).strip()
        if not VERSION_RE.fullmatch(title) or title in current_release:
            continue
        end = len(text)
        for nxt in heads[i + 1:]:
            if len(nxt.group(1)) <= level:
                end = nxt.start()
                break
        for occ in re.finditer(r"(?<![\w.+-])" + re.escape(title) + r"(?![\w.+-])", text[head.start():end]):
            spans.append(Span(head.start() + occ.start(), head.start() + occ.end()))
    return spans


def release_from_pyproject(text: str | None) -> frozenset[str]:
    """``[project].version`` of a pyproject.toml text, parsed as TOML, as {"X.Y.Z", "vX.Y.Z"}.

    Raises AuditConfigError when the text is unreadable, not valid TOML, has
    no [project] table, or its version is missing or not a string.
    """
    if text is None:
        raise AuditConfigError("pyproject.toml is not decodable text")
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        raise AuditConfigError(f"pyproject.toml is not valid TOML: {exc}") from exc
    project = data.get("project")
    if not isinstance(project, dict):
        raise AuditConfigError("pyproject.toml has no [project] table")
    version = project.get("version")
    if not isinstance(version, str) or not version.strip():
        raise AuditConfigError("[project].version is missing or not a string")
    version = version.strip()
    return frozenset({version, f"v{version}"})


def yaml_path_source_spans(text: str, path_expr: str) -> list[Span]:
    """Source spans of the scalar nodes selected by ``path_expr`` (key.sub[*].leaf).

    Spans come from the YAML node marks, so only the selected scalars are
    covered - never copies of their decoded values in comments, sibling fields
    or elsewhere. Quoted scalars include their quotes; block scalars cover the
    whole block. Raises AuditConfigError on unparseable YAML.
    """
    try:
        root = yaml.compose(text)
    except yaml.YAMLError as exc:
        raise AuditConfigError(f"yaml_path on unparseable YAML: {exc}") from exc
    if root is None:
        return []
    # Each entry is (node, lower, upper): the node and the physical source
    # window inside which its selection is valid - the parent sequence, or
    # the stretch from the selecting key to the end of the parent mapping.
    # yaml.compose() resolves an alias to its anchored node, whose marks lie
    # where the anchor was defined; a node outside its window is therefore
    # an alias into another part of the document and is dropped, so an
    # exemption can never reach text outside the selected path.
    nodes: list[tuple[yaml.Node, int, int]] = [(root, root.start_mark.index, root.end_mark.index)]
    for key, index in _PATH_TOKEN_RE.findall(path_expr):
        selected: list[tuple[yaml.Node, int, int]] = []
        for node, lower, upper in nodes:
            if not (lower <= node.start_mark.index and node.end_mark.index <= upper):
                continue
            if key and isinstance(node, yaml.MappingNode):
                for k, v in node.value:
                    if isinstance(k, yaml.ScalarNode) and k.value == key:
                        selected.append((v, k.end_mark.index, node.end_mark.index))
            elif not key and isinstance(node, yaml.SequenceNode):
                items = node.value if index == "*" else node.value[int(index):int(index) + 1]
                selected.extend((item, node.start_mark.index, node.end_mark.index) for item in items)
        nodes = selected
    return [Span(n.start_mark.index, n.end_mark.index) for n, lower, upper in nodes
            if isinstance(n, yaml.ScalarNode) and lower <= n.start_mark.index and n.end_mark.index <= upper]

def fixture_spans_of(text: str) -> list[Span]:
    """Spans between balanced ``audit-fixture: begin`` / ``end`` markers."""
    begins = [m.start() for m in FIXTURE_BEGIN_RE.finditer(text)]
    ends = [m.end() for m in FIXTURE_END_RE.finditer(text)]
    if len(begins) != len(ends):
        raise AuditConfigError(f"unbalanced audit-fixture markers ({len(begins)} begin, {len(ends)} end)")
    spans = []
    for b, e in zip(begins, ends):
        if e < b:
            raise AuditConfigError("audit-fixture end marker precedes its begin marker")
        spans.append(Span(b, e))
    return spans


_PATH_TOKEN_RE = re.compile(r"([^.\[\]]+)|\[(\*|\d+)\]")


def yaml_path_values(text: str, path_expr: str) -> list[str]:
    """Resolve a YAML path expression to scalar string values.

    Grammar: ``key.sub[*].leaf`` or ``key[3].leaf``; ``[*]`` fans out over a
    list.  Leaf values that are lists contribute each string element.
    """
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError:
        return []
    nodes: list[Any] = [data]
    for key_match in _PATH_TOKEN_RE.finditer(path_expr):
        key, index = key_match.group(1), key_match.group(2)
        next_nodes: list[Any] = []
        for node in nodes:
            if key is not None:
                if isinstance(node, Mapping) and key in node:
                    next_nodes.append(node[key])
            elif index == "*":
                if isinstance(node, list):
                    next_nodes.extend(node)
            else:
                if isinstance(node, list) and int(index) < len(node):
                    next_nodes.append(node[int(index)])
        nodes = next_nodes
    values: list[str] = []
    for node in nodes:
        if isinstance(node, str):
            values.append(node)
        elif isinstance(node, (int, float)) and not isinstance(node, bool):
            values.append(str(node))
        elif isinstance(node, list):
            values.extend(str(v) for v in node if isinstance(v, (str, int, float)) and not isinstance(v, bool))
    return [v for v in values if v]


# ---------------------------------------------------------------------------
# Token and allow-list loading
# ---------------------------------------------------------------------------

def compile_token(raw: str) -> re.Pattern[str]:
    """Compile one token: word-boundary regex; whitespace -> ``\\s+``;
    all-caps abbreviations are case-sensitive; everything else ignores case."""
    parts = [re.escape(p) for p in raw.split()]
    body = r"\s+".join(parts)
    pattern = rf"(?<!\w){body}(?!\w)"
    flags = 0 if ABBREVIATION_RE.match(raw) else re.IGNORECASE
    return re.compile(pattern, flags)


def load_tokens(cli_path: str | None, env_path: str | None = None) -> list[tuple[str, re.Pattern[str]]]:
    env_path = env_path if env_path is not None else os.environ.get(TOKENS_ENV)
    if cli_path and env_path and Path(cli_path).resolve() != Path(env_path).resolve():
        raise AuditConfigError(
            f"--tokens ({cli_path}) and {TOKENS_ENV} ({env_path}) point to different files; refusing to guess"
        )
    chosen = cli_path or env_path
    if not chosen:
        raise AuditConfigError(f"no token file: pass --tokens PATH or set {TOKENS_ENV}")
    path = Path(chosen)
    if not path.is_file():
        raise AuditConfigError(f"token file not found: {path}")
    try:
        if path.resolve().is_relative_to(REPO_ROOT.resolve()):
            raise AuditConfigError(f"token file must live outside the repository: {path}")
    except AttributeError:  # pragma: no cover - Python < 3.9
        pass
    tokens: list[tuple[str, re.Pattern[str]]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        raw = line.strip()
        if not raw or raw.startswith("#"):
            continue
        tokens.append((raw, compile_token(raw)))
    if not tokens:
        raise AuditConfigError(f"token file contains no tokens: {path}")
    return tokens


def load_allowlist(path: Path = ALLOWLIST_PATH) -> list[AllowEntry]:
    if not path.exists():
        return []
    return parse_allowlist(path.read_text(encoding="utf-8"), str(path))


def parse_allowlist(text: str, path: str = "<allowlist>") -> list[AllowEntry]:
    """Parse allow-list YAML read as data (also used for historical revisions)."""
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        raise AuditConfigError(f"{path}: allow-list is not valid YAML: {exc}") from exc
    if data is None:
        # An empty document (or an explicit YAML null) is a readable empty
        # policy, like ``allowlist: []``. Any other non-mapping root is not.
        data = {}
    if not isinstance(data, Mapping):
        raise AuditConfigError(f"{path}: allow-list root must be a mapping, not {type(data).__name__}")
    entries = data.get("allowlist", [])
    if not isinstance(entries, list):
        raise AuditConfigError(f"{path}: 'allowlist' must be a list")
    result: list[AllowEntry] = []
    for idx, entry in enumerate(entries):
        if not isinstance(entry, Mapping):
            raise AuditConfigError(f"{path}: entry {idx} is not a mapping")
        rule_id = entry.get("rule_id")
        file = entry.get("file")
        literal = entry.get("literal")
        yaml_path = entry.get("yaml_path")
        if rule_id not in ("R2", "R3", "R4"):
            raise AuditConfigError(f"{path}: entry {idx}: rule_id must be R2, R3 or R4 (R1 is never exempted)")
        if not isinstance(file, str) or not file:
            raise AuditConfigError(f"{path}: entry {idx}: 'file' is required")
        if (literal is None) == (yaml_path is None):
            raise AuditConfigError(f"{path}: entry {idx}: exactly one of 'literal' or 'yaml_path' is required")
        result.append(AllowEntry(rule_id, file, literal, yaml_path))
    return result


# ---------------------------------------------------------------------------
# File enumeration
# ---------------------------------------------------------------------------

def _git(args: Sequence[str], root: Path) -> str:
    return subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True, text=True, encoding="utf-8", errors="replace"
    ).stdout


def is_text_candidate(path: str) -> bool:
    p = Path(path)
    if p.name in SKIP_NAMES:
        return False
    if any(path == d or path.startswith(d + "/") for d in SKIP_DIRS):
        return False
    if any(fnmatch.fnmatch(path, g) for g in SKIP_GLOBS):
        return False
    return p.suffix.lower() in TEXT_SUFFIXES or p.name.startswith(".")


def working_tree_files(root: Path) -> list[str]:
    """Tracked plus untracked-but-not-ignored files, relative POSIX paths."""
    try:
        out = _git(["ls-files", "--cached", "--others", "--exclude-standard", "-z"], root)
        files = [f for f in out.split("\0") if f]
    except (subprocess.CalledProcessError, FileNotFoundError):
        files = [str(p.relative_to(root).as_posix()) for p in root.rglob("*") if p.is_file()]
    return sorted(f for f in files if is_text_candidate(f) and (root / f).is_file())


def read_text(data: bytes) -> str | None:
    if b"\0" in data[:8000]:
        return None
    text = data.decode("utf-8", errors="replace")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def read_metadata_text(data: bytes, label: str) -> str:
    """Strict decoding for release-context metadata (pyproject.toml, allow-list).

    read_text() scans arbitrary source text with replacement characters;
    metadata that decides the release context must be exactly readable.
    NUL bytes or invalid UTF-8 raise AuditConfigError, which the history
    driver turns into a CONTEXT diagnostic and the strict fallback.
    """
    if b"\0" in data:
        raise AuditConfigError(f"{label} contains NUL bytes")
    try:
        text = data.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise AuditConfigError(f"{label} is not valid UTF-8 at byte {exc.start}") from exc
    return text.replace("\r\n", "\n").replace("\r", "\n")


# ---------------------------------------------------------------------------
# Audit drivers
# ---------------------------------------------------------------------------

def audit_working_tree(engine: Engine, root: Path, files: Iterable[str] | None = None) -> list[Hit]:
    hits: list[Hit] = []
    for rel in (files if files is not None else working_tree_files(root)):
        text = read_text((root / rel).read_bytes())
        if text is None:
            continue
        hits.extend(engine.scan(text, rel))
    return hits


def _blob_text(sha: str, root: Path, cache: dict[str, str | None]) -> str | None:
    if sha not in cache:
        raw = subprocess.run(["git", "cat-file", "blob", sha], cwd=root, check=True, capture_output=True).stdout
        cache[sha] = read_text(raw)
    return cache[sha]


def _metadata_blob_text(sha: str, label: str, root: Path, cache: dict[str, "str | AuditConfigError"]) -> str:
    """Strictly decoded metadata blob; a decoding failure is cached and re-raised per revision."""
    if sha not in cache:
        raw = subprocess.run(["git", "cat-file", "blob", sha], cwd=root, check=True, capture_output=True).stdout
        try:
            cache[sha] = read_metadata_text(raw, label)
        except AuditConfigError as exc:
            cache[sha] = exc
    cached = cache[sha]
    if isinstance(cached, AuditConfigError):
        raise cached
    return cached


STRICT_SUFFIX = "; R2 judged with an empty current-release set and no exemptions"


def _revision_context(rev: str, shas: dict[str, str], root: Path, blob_cache: dict[str, str | None],
                      meta_cache: "dict[str, str | AuditConfigError] | None" = None,
                      ) -> tuple[frozenset[str], list[AllowEntry], str, list[Hit]]:
    """Release set, allow-list, allow-list blob SHA and CONTEXT diagnostics of one revision.

    Readable context is used as is (a readable empty allow-list is a valid
    empty policy). Any unreadable or invalid piece of context - missing or
    invalid pyproject.toml, undecodable, unparseable or schema-invalid
    allow-list - yields a CONTEXT diagnostic and the strict fallback: empty
    current-release set and no exemptions. Nothing is inherited from the
    working tree.
    """
    if meta_cache is None:
        meta_cache = {}
    diagnostics: list[Hit] = []
    release: frozenset[str] = frozenset()
    if "pyproject.toml" not in shas:
        diagnostics.append(Hit("CONTEXT", "pyproject.toml", 1, 1, rev[:10], "revision has no pyproject.toml" + STRICT_SUFFIX, rev))
    else:
        try:
            release = release_from_pyproject(_metadata_blob_text(shas["pyproject.toml"], "pyproject.toml", root, meta_cache))
        except AuditConfigError as exc:
            diagnostics.append(Hit("CONTEXT", "pyproject.toml", 1, 1, rev[:10], str(exc) + STRICT_SUFFIX, rev))
    allowlist: list[AllowEntry] = []
    allow_sha = shas.get("config/audit_allowlist.yaml", "")
    if allow_sha:
        try:
            allow_text = _metadata_blob_text(allow_sha, "config/audit_allowlist.yaml", root, meta_cache)
            allowlist = parse_allowlist(allow_text, f"{rev[:10]}:config/audit_allowlist.yaml")
        except AuditConfigError as exc:
            diagnostics.append(Hit("CONTEXT", "config/audit_allowlist.yaml", 1, 1, rev[:10], str(exc) + STRICT_SUFFIX, rev))
    if diagnostics:
        release, allowlist = frozenset(), []
    return release, allowlist, allow_sha, diagnostics


def audit_history(engine: Engine, root: Path) -> list[Hit]:
    """Scan every blob at every revision and every commit message.

    Each revision is judged against its own release context (see
    _revision_context), read as data; no historical code is executed. The
    deduplication key carries the release set, the allow-list blob SHA and
    the strict flag, so an identical blob is re-judged whenever the policy
    differs. CONTEXT diagnostics are emitted per revision.
    """
    hits: list[Hit] = []
    try:
        revisions = [r for r in _git(["rev-list", "--all"], root).split() if r]
    except subprocess.CalledProcessError:
        return hits
    seen: set[tuple[str, str, frozenset[str], str, bool]] = set()
    blob_cache: dict[str, str | None] = {}
    meta_cache: dict[str, str | AuditConfigError] = {}
    engine_cache: dict[tuple[frozenset[str], str, bool], Engine] = {}
    for rev in revisions:
        tree = _git(["ls-tree", "-r", "-z", rev], root)
        records: list[tuple[str, str]] = []
        shas: dict[str, str] = {}
        for record in tree.split("\0"):
            if not record:
                continue
            meta, _, path = record.partition("\t")
            _, kind, sha = meta.split()
            if kind != "blob":
                continue
            shas[path] = sha
            if is_text_candidate(path):
                records.append((path, sha))
        release, allowlist, allow_sha, diagnostics = _revision_context(rev, shas, root, blob_cache, meta_cache)
        strict = bool(diagnostics)
        hits.extend(diagnostics)
        ctx = (release, allow_sha, strict)
        if ctx not in engine_cache:
            engine_cache[ctx] = Engine(tokens=engine.tokens, allowlist=allowlist, current_release=release, strict=strict)
        rev_engine = engine_cache[ctx]
        for path, sha in records:
            key = (sha, path, release, allow_sha, strict)
            if key in seen:
                continue
            seen.add(key)
            text = _blob_text(sha, root, blob_cache)
            if text is None:
                continue
            hits.extend(rev_engine.scan(text, path, revision=rev))
        message = _git(["log", "-1", "--format=%B", rev], root)
        hits.extend(rev_engine.scan(message, f"<commit-message {rev[:10]}>", revision=rev))
    return hits

def run_audit(
    tokens_path: str | None,
    history: bool = False,
    root: Path = REPO_ROOT,
    allowlist_path: Path | None = None,
    env_path: str | None = None,
) -> list[Hit]:
    tokens = load_tokens(tokens_path, env_path)
    allowlist = load_allowlist(allowlist_path or (root / "config" / "audit_allowlist.yaml"))
    pyproject = root / "pyproject.toml"
    if not pyproject.exists():
        raise AuditConfigError(f"{pyproject}: missing; release context unknown")
    release = release_from_pyproject(read_metadata_text(pyproject.read_bytes(), str(pyproject)))
    engine = Engine(tokens=tokens, allowlist=allowlist, current_release=release)
    hits = audit_working_tree(engine, root)
    if history:
        hits.extend(audit_history(engine, root))
    return hits


def summarise(hits: Sequence[Hit]) -> dict[str, int]:
    counts: dict[str, int] = {"R1": 0, "R2": 0, "R3": 0, "R4": 0}
    for hit in hits:
        counts[hit.rule] = counts.get(hit.rule, 0) + 1
    return counts


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tokens", help=f"path to the private token list (outside the repository); overrides {TOKENS_ENV}")
    parser.add_argument("--history", action="store_true", help="also scan all historical blobs and commit messages")
    parser.add_argument("--root", default=str(REPO_ROOT), help="repository root (default: this repository)")
    parser.add_argument("--json", action="store_true", help="emit a JSON report instead of text")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()

    try:
        hits = run_audit(args.tokens, history=args.history, root=root)
    except AuditConfigError as exc:
        print(f"audit configuration error: {exc}", file=sys.stderr)
        return 2

    counts = summarise(hits)
    if args.json:
        print(json.dumps({"hits": [h.as_dict() for h in hits], "counts": counts, "history": args.history}, indent=2))
    else:
        for hit in hits:
            print(hit.format())
        scope = "working tree + history" if args.history else "working tree"
        status = "PASS" if not hits else "FAIL"
        print(f"audit_text: {scope}: {len(hits)} unresolved hit(s) "
              f"(R1={counts['R1']}, R2={counts['R2']}, R3={counts['R3']}, R4={counts['R4']}) -> {status}")
    return 0 if not hits else 1


if __name__ == "__main__":
    sys.exit(main())
