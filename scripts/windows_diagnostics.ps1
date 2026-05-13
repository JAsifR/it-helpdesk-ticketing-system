# Windows IT Support Diagnostic Script
# Run in PowerShell as a technician-style evidence collection script.

Write-Host "=== Windows Support Diagnostics ===" -ForegroundColor Cyan
Write-Host "Computer: $env:COMPUTERNAME"
Write-Host "User: $env:USERNAME"
Write-Host "Timestamp: $(Get-Date)"
Write-Host ""

Write-Host "--- IP Configuration ---" -ForegroundColor Yellow
Get-NetIPConfiguration | Format-Table -AutoSize

Write-Host "--- DNS Test: microsoft.com ---" -ForegroundColor Yellow
try { Resolve-DnsName microsoft.com -ErrorAction Stop | Select-Object -First 3 | Format-Table -AutoSize }
catch { Write-Host "DNS lookup failed: $($_.Exception.Message)" -ForegroundColor Red }

Write-Host "--- Gateway / Internet Connectivity ---" -ForegroundColor Yellow
Test-Connection 8.8.8.8 -Count 2 -ErrorAction SilentlyContinue
Test-Connection microsoft.com -Count 2 -ErrorAction SilentlyContinue

Write-Host "--- Disk Space ---" -ForegroundColor Yellow
Get-PSDrive -PSProvider FileSystem | Select-Object Name, Used, Free | Format-Table -AutoSize

Write-Host "--- Top Processes by CPU ---" -ForegroundColor Yellow
Get-Process | Sort-Object CPU -Descending | Select-Object -First 10 Name, Id, CPU, WorkingSet | Format-Table -AutoSize

Write-Host "--- Recent System Errors ---" -ForegroundColor Yellow
Get-WinEvent -LogName System -MaxEvents 20 | Where-Object {$_.LevelDisplayName -eq "Error"} | Select-Object TimeCreated, ProviderName, Id, Message | Format-List
