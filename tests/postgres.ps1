param(
    [ValidateSet('check','start','stop')] [string]$Action = 'check',
    [string]$Bin = 'C:\Program Files\PostgreSQL\18\bin'
)
$ErrorActionPreference = 'Stop'
$root = Join-Path $PSScriptRoot '..\.local'
$data = Join-Path $root 'pgdata'
$passwordFile = Join-Path $root 'pg-password'
$control = Join-Path $Bin 'pg_ctl.exe'
if ($Action -eq 'stop') {
    & $control -D $data -m fast -w stop
    exit $LASTEXITCODE
}
if (!(Test-Path $root)) {
    New-Item -ItemType Directory -Path $root | Out-Null
    $sid = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
    & icacls.exe $root /inheritance:r /grant:r "*$($sid):(OI)(CI)F"
    if ($LASTEXITCODE) { throw 'Cannot protect database files' }
    $random = New-Object byte[] 32
    $rng = [Security.Cryptography.RandomNumberGenerator]::Create()
    $rng.GetBytes($random)
    $rng.Dispose()
    [Convert]::ToBase64String($random) | Set-Content -Encoding ascii $passwordFile
}
if (!(Test-Path $passwordFile)) { throw 'Missing local credential' }
if (!(Test-Path $data)) {
    & "$Bin\initdb.exe" -D $data -U foundation -A scram-sha-256 --pwfile=$passwordFile --encoding=UTF8 --locale=C
    if ($LASTEXITCODE) { throw 'initdb failed' }
}
& $control -D $data -l "$root\postgres.log" -o '-h 127.0.0.1 -p 55432' -w start
if ($LASTEXITCODE) { throw 'Cluster did not start. Check port and local log.' }
if ($Action -eq 'start') { return }
$oldPassword = $env:PGPASSWORD
try {
    $env:PGPASSWORD = Get-Content $passwordFile
    & "$Bin\psql.exe" -X -w -h 127.0.0.1 -p 55432 -U foundation -d postgres -v ON_ERROR_STOP=1 -Atc 'SELECT 1;'
    if ($LASTEXITCODE) { throw 'Connection check failed' }
} finally {
    $env:PGPASSWORD = $oldPassword
    & $control -D $data -m fast -w stop
    if ($LASTEXITCODE) { throw 'Stop failed' }
}
