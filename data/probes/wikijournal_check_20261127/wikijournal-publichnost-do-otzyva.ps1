$ErrorActionPreference = 'Stop'
$L   = $PSScriptRoot
$in  = Join-Path $L 'wikijournal-135-rabot.csv'
$out = Join-Path $L 'wikijournal-publichnost-do-otzyva-20261127.csv'
if (-not (Test-Path $in)) { throw "Net faila $in" }
$api = 'https://en.wikiversity.org/w/api.php'
$ua  = @{ 'User-Agent' = 'prc-platform-dataset-check/1.6.0 (local register check)' }
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

function Get-Api([string]$query) {
    for ($i = 1; $i -le 3; $i++) {
        try { return Invoke-RestMethod -Uri "$api`?$query" -Headers $ua -TimeoutSec 30 }
        catch { Start-Sleep -Seconds (5 * $i) }
    }
    return $null
}

$rows = Import-Csv $in -Encoding UTF8
"Strok na vhode: $($rows.Count)"
$res = foreach ($r in $rows) {
    $t = [uri]::EscapeDataString($r.title)
    $a = Get-Api "action=query&format=json&formatversion=2&redirects=1&prop=revisions&rvdir=newer&rvlimit=1&rvprop=ids%7Ctimestamp&titles=$t"
    Start-Sleep -Milliseconds 700
    $b = Get-Api "action=query&format=json&formatversion=2&list=logevents&letype=import&lelimit=5&letitle=$t"
    Start-Sleep -Milliseconds 700
    $pg = if ($a) { $a.query.pages[0] } else { $null }
    $first = if ($pg -and $pg.revisions) { $pg.revisions[0].timestamp } else { '' }
    $imp = if ($b -and $b.query.logevents) { @($b.query.logevents | Sort-Object timestamp)[0].timestamp } else { '' }
    $state = if (-not $a) { 'request_failed' } elseif ($pg.missing) { 'page_missing' } elseif (-not $first) { 'no_revision' } else { 'ok' }
    $days = ''
    if ($first) { $days = [int]([datetime]$r.first_review - ([datetime]$first).ToUniversalTime().Date).TotalDays }
    [pscustomobject]@{
        title = $r.title; resolved_title = $pg.title; first_review = $r.first_review
        first_revision_utc = $first; first_revid = if ($first) { $pg.revisions[0].revid } else { '' }
        import_log_utc = $imp; days_text_before_review = $days; state = $state
    }
}
$res | Export-Csv $out -NoTypeInformation -Encoding UTF8
$ok = @($res | Where-Object state -eq 'ok')
"Strok: $($res.Count); ok: $($ok.Count); ne ok: $($res.Count - $ok.Count)"
"Tekst ranshe otzyva (days >= 0): $(@($ok | Where-Object { $_.days_text_before_review -ge 0 }).Count)"
"Tekst pozzhe otzyva (days < 0):  $(@($ok | Where-Object { $_.days_text_before_review -lt 0 }).Count)"
"S zapisyu importa: $(@($ok | Where-Object import_log_utc).Count)"
Get-FileHash $out -Algorithm SHA256 | Format-List Path, Hash
