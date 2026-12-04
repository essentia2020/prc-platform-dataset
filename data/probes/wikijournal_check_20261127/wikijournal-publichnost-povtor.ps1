$ErrorActionPreference = 'Stop'
$L   = $PSScriptRoot
$in  = Join-Path $L 'wikijournal-publichnost-do-otzyva-20261127.csv'
$out = Join-Path $L 'wikijournal-publichnost-do-otzyva-20261127-r2.csv'
if (-not (Test-Path $in)) { throw "Net faila $in" }
$api = 'https://en.wikiversity.org/w/api.php'
$ua  = @{ 'User-Agent' = 'prc-platform-dataset-check/1.6.0 (local register check)' }
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

function Get-First([string]$title) {
    $t = [uri]::EscapeDataString($title)
    for ($i = 1; $i -le 4; $i++) {
        try {
            $a = Invoke-RestMethod -Uri "$api`?action=query&format=json&formatversion=2&redirects=1&prop=revisions&rvdir=newer&rvlimit=1&rvprop=ids%7Ctimestamp&titles=$t" -Headers $ua -TimeoutSec 30
            Start-Sleep -Milliseconds 2000
            return $a.query.pages[0]
        } catch { Start-Sleep -Seconds (10 * $i) }
    }
    return $null
}

$rows = Import-Csv $in -Encoding UTF8
$retry = @($rows | Where-Object state -ne 'ok').Count
"Strok na vhode: $($rows.Count); povtor: $retry"
$res = foreach ($r in $rows) {
    $talk = ''
    if ($r.state -ne 'ok') {
        $pg = Get-First $r.title
        if (-not $pg) { $r.state = 'request_failed' }
        elseif ($pg.missing) { $r.state = 'page_missing'; $r.resolved_title = $pg.title }
        else {
            $r.resolved_title = $pg.title
            $r.first_revision_utc = $pg.revisions[0].timestamp
            $r.first_revid = $pg.revisions[0].revid
            $r.days_text_before_review = [int]([datetime]$r.first_review - ([datetime]$r.first_revision_utc).ToUniversalTime().Date).TotalDays
            $r.state = 'ok_retry'
        }
    }
    if ($r.state -like 'ok*' -and [int]$r.days_text_before_review -le 0) {
        $tp = Get-First ("Talk:" + $r.title)
        if ($tp -and $tp.revisions) { $talk = $tp.revisions[0].timestamp }
    }
    $r | Add-Member -NotePropertyName talk_first_revision_utc -NotePropertyValue $talk -PassThru
}
$res | Export-Csv $out -NoTypeInformation -Encoding UTF8
$ok = @($res | Where-Object { $_.state -like 'ok*' })
"Strok: $($res.Count); ok: $($ok.Count); ne ok: $($res.Count - $ok.Count)"
"days > 0:  $(@($ok | Where-Object { [int]$_.days_text_before_review -gt 0 }).Count)"
"days = 0:  $(@($ok | Where-Object { [int]$_.days_text_before_review -eq 0 }).Count)"
"days < 0:  $(@($ok | Where-Object { [int]$_.days_text_before_review -lt 0 }).Count)"
"S datoy stranitsy obsuzhdeniya: $(@($res | Where-Object talk_first_revision_utc).Count)"
Get-FileHash $out -Algorithm SHA256 | Format-List Path, Hash
