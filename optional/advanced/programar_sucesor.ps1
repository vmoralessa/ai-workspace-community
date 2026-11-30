[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)][ValidatePattern('^[A-Za-z0-9][A-Za-z0-9_-]{0,79}$')][string]$Job,
    [Parameter(Mandatory)][string]$Repo,
    [Parameter(Mandatory)][string]$Receipt,
    [Parameter(Mandatory)][string]$Python,
    [Parameter(Mandatory)][datetime]$At
)

$ErrorActionPreference = 'Stop'
$At = $At.ToLocalTime()
$now = Get-Date
if ($At -le $now.AddSeconds(15) -or $At -gt $now.AddHours(24)) {
    throw 'Choose a local start time between 15 seconds and 24 hours ahead.'
}

$repoPath = (Resolve-Path -LiteralPath $Repo).ProviderPath
$pythonPath = (Resolve-Path -LiteralPath $Python).ProviderPath
$publisher = Join-Path $PSScriptRoot 'publicar_candidato.py'
$receiptPath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Receipt)
if (!(Test-Path -LiteralPath $repoPath -PathType Container) -or
    !(Test-Path -LiteralPath $publisher -PathType Leaf) -or
    !(Test-Path -LiteralPath $pythonPath -PathType Leaf) -or
    !(Test-Path -LiteralPath (Split-Path -Parent $receiptPath) -PathType Container) -or
    (Test-Path -LiteralPath $receiptPath)) {
    throw 'Expected an existing checkout and Python executable, and a new receipt path.'
}

# Trim a trailing separator so it cannot escape the closing argument quote.
$repoArgument = $repoPath.TrimEnd('\', '/') + '\.'
$argument = '"{0}" --resume --repo "{1}" --job "{2}" --receipt "{3}"' -f
    $publisher, $repoArgument, $Job, $receiptPath
$name = "AIWS-Resume-$Job"
$action = New-ScheduledTaskAction -Execute $pythonPath -Argument $argument -WorkingDirectory $repoPath
$trigger = New-ScheduledTaskTrigger -Once -At $At
$trigger.EndBoundary = $At.AddMinutes(5).ToString('yyyy-MM-ddTHH:mm:ss')
$identity = [Security.Principal.WindowsIdentity]::GetCurrent().Name
$principal = New-ScheduledTaskPrincipal -UserId $identity -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 2) -DeleteExpiredTaskAfter (New-TimeSpan -Days 1)
if ($PSCmdlet.ShouldProcess($name, 'Register one-time recovery task')) {
    Register-ScheduledTask -TaskName $name -Action $action -Trigger $trigger -Principal $principal -Settings $settings
}
