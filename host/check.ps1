Get-Service *sunshine* | Format-Table -AutoSize Name,Status
Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notlike '127.*' -and $_.IPAddress -notlike '169.*' } | Format-Table -AutoSize InterfaceAlias,IPAddress
$l = 'C:\Program Files\Sunshine\config\sunshine.log'
if (Test-Path $l) { Get-Content $l | Select-String -Pattern 'encoder|nvenc|Found|Fatal|Error|Warning' | Select-Object -Last 30 }
