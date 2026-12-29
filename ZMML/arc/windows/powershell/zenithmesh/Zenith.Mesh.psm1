Set-StrictMode -Version Latest

function Get-ZenithCapabilitySnapshot {
    [CmdletBinding()]
    param()

    $os = Get-CimInstance Win32_OperatingSystem
    $cpu = Get-CimInstance Win32_Processor
    [pscustomobject]@{
        SchemaVersion = '0.1'
        CapturedAtUtc = [DateTimeOffset]::UtcNow.ToString('O')
        OperatingSystem = $os.Caption
        OperatingSystemVersion = $os.Version
        CpuName = @($cpu.Name)
        LogicalProcessors = ($cpu | Measure-Object -Property NumberOfLogicalProcessors -Sum).Sum
        Source = 'Windows.CIM'
    }
}

function Invoke-ZenithWslWorker {
    [CmdletBinding(SupportsShouldProcess)]
    param(
        [Parameter(Mandatory)][ValidatePattern('^[A-Za-z0-9._-]+$')][string]$Distribution,
        [Parameter(Mandatory)][ValidatePattern('^[A-Za-z0-9_./-]+$')][string]$Worker,
        [Parameter(Mandatory)][string]$ManifestPath
    )

    $resolvedManifest = (Resolve-Path -LiteralPath $ManifestPath -ErrorAction Stop).Path
    if ($PSCmdlet.ShouldProcess($Distribution, "Run signed Zenith worker $Worker")) {
        & wsl.exe --distribution $Distribution --exec $Worker --manifest $resolvedManifest
        if ($LASTEXITCODE -ne 0) { throw "WSL worker exited with code $LASTEXITCODE." }
    }
}

Export-ModuleMember -Function Get-ZenithCapabilitySnapshot, Invoke-ZenithWslWorker
