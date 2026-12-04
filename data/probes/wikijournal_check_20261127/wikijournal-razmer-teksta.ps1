$ErrorActionPreference = 'Stop'
$L   = $PSScriptRoot
$in  = Join-Path $L 'wikijournal-publichnost-do-otzyva-20261127-r2.csv'
$out = Join-Path $L 'wikijournal-razmer-teksta-20261127.csv'
if (-not (Test-Path $in)) { throw "Net faila $in" }
if (Test-Path $out) { Remove-Item $out }
$api = 'https://en.wikiversity.org/w/api.php'
$ua  = @{ 'User-Agent' = 'prc-platform-dataset-check/1.6.0 (local register check)' }
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

function Get-Page([string]$title, [string]$before) {
    $t = [uri]::EscapeDataString($title)
    $s = [uri]::EscapeDataString($before)
    for ($i = 1; $i -le 4; $i++) {
        try {
            $a = Invoke-RestMethod -Uri "$api`?action=query&format=json&formatversion=2&redirects=1&prop=revisions%7Cinfo&rvstart=$s&rvdir=older&rvlimit=1&rvprop=ids%7Ctimestamp%7Csize&titles=$t" -Headers $ua -TimeoutSec 30
            Start-Sleep -Milliseconds 2000
            return $a.query.pages[0]
        } catch { Start-Sleep -Seconds (10 * $i) }
    }
    return $null
}

$rows = Import-Csv $in -Encoding UTF8
"Strok na vhode: $($rows.Count)"
$n = 0
foreach ($r in $rows) {
    $n++
    $pg = Get-Page $r.title ($r.first_review + 'T23:59:59Z')
    $state = 'ok'; $sz = ''; $rid = ''; $ts = ''; $now = ''; $share = ''
    if (-not $pg) { $state = 'request_failed' }
    elseif ($pg.missing) { $state = 'page_missing' }
    else {
        $now = $pg.length
        if ($pg.revisions) {
            $sz = $pg.revisions[0].size; $rid = $pg.revisions[0].revid; $ts = $pg.revisions[0].timestamp
            if ([int]$now -gt 0) { $share = [math]::Round(100 * [int]$sz / [int]$now) }
        } else { $state = 'no_revision_by_review_date' }
    }
    [pscustomobject]@{
        title = $r.title; resolved_title = $pg.title; first_review = $r.first_review
        days_text_before_review = $r.days_text_before_review
        revid_at_review = $rid; revision_utc_at_review = $ts
        size_at_review = $sz; size_now = $now; share_of_now_pct = $share; state = $state
    } | Export-Csv $out -NoTypeInformation -Encoding UTF8 -Append
    if ($n % 25 -eq 0) { "  $n" }
}
$res = Import-Csv $out -Encoding UTF8
$ok = @($res | Where-Object state -eq 'ok')
"Strok: $($res.Count); ok: $($ok.Count)"
$res | Group-Object state | ForEach-Object { "  $($_.Name): $($_.Count)" }
"size_at_review < 1000:      $(@($ok | Where-Object { [int]$_.size_at_review -lt 1000 }).Count)"
"size_at_review 1000-4999:   $(@($ok | Where-Object { [int]$_.size_at_review -ge 1000 -and [int]$_.size_at_review -lt 5000 }).Count)"
"size_at_review >= 5000:     $(@($ok | Where-Object { [int]$_.size_at_review -ge 5000 }).Count)"
"share_of_now >= 50 pct:     $(@($ok | Where-Object { $_.share_of_now_pct -ne '' -and [int]$_.share_of_now_pct -ge 50 }).Count)"
"share_of_now < 50 pct:      $(@($ok | Where-Object { $_.share_of_now_pct -ne '' -and [int]$_.share_of_now_pct -lt 50 }).Count)"
Get-FileHash $out -Algorithm SHA256 | Format-List Path, Hash
