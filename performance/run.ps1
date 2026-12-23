# Runs the test plan without the GUI, builds the HTML report and checks the result.
#   .\run.ps1 smoke
#   .\run.ps1 load
# Extra -Jname=value arguments override the settings in config/<profile>.properties.
param(
    [ValidateSet('smoke', 'load')][string]$TestProfile = 'smoke',
    [int]$P95LimitMs = 1500,
    [Parameter(ValueFromRemainingArguments)][string[]]$JMeterArgs
)
$ErrorActionPreference = 'Stop'
$out = "$PSScriptRoot\results\$(Get-Date -Format 'yyyyMMdd-HHmmss')-$TestProfile"
New-Item -ItemType Directory $out | Out-Null

& jmeter -n -t "$PSScriptRoot\restful-booker.jmx" -q "$PSScriptRoot\config\$TestProfile.properties" `
    -l "$out\results.jtl" -j "$out\jmeter.log" -e -o "$out\report" @JMeterArgs

# JMeter exits with 0 even when requests fail, so the result is read from the report.
$statsFile = "$out\report\statistics.json"
if (-not (Test-Path $statsFile)) {
    Write-Host "FAILED: no report was created. See $out\jmeter.log"
    exit 1
}
$stats = (Get-Content $statsFile -Raw | ConvertFrom-Json).PSObject.Properties.Value
$total = $stats | Where-Object transaction -eq 'Total'
$requests = $stats | Where-Object transaction -ne 'Total' | Sort-Object transaction
$requests | Format-Table @{ n = 'Request'; e = { $_.transaction } },
    @{ n = 'Count'; e = { $_.sampleCount } },
    @{ n = 'Failed'; e = { $_.errorCount } },
    @{ n = 'Avg ms'; e = { [math]::Round($_.meanResTime) } },
    @{ n = 'P95 ms'; e = { [math]::Round($_.pct2ResTime) } },
    @{ n = 'Max ms'; e = { [math]::Round($_.maxResTime) } } -AutoSize | Out-String | Write-Host
Write-Host "Report: $out\report\index.html"

# Setup and teardown are single requests, so the time limit only covers the user requests.
$slow = @($requests | Where-Object { $_.transaction -match '^(Browse|Manage)' -and $_.pct2ResTime -gt $P95LimitMs })
if ($total.errorCount -gt 0 -or $slow.Count -gt 0) {
    Write-Host "FAILED: $($total.errorCount) of $($total.sampleCount) requests failed, $($slow.Count) request types over the $P95LimitMs ms limit"
    exit 1
}
Write-Host "PASSED: $($total.sampleCount) requests, 0 failed, all within the $P95LimitMs ms limit"
