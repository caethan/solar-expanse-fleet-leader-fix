<#
.SYNOPSIS
    Build the FleetLeaderFix BepInEx mod and install it into the game's plugins folder.
.DESCRIPTION
    Override the game path with -GameRoot or the SOLAR_EXPANSE_ROOT environment variable.
#>
param(
    [string]$GameRoot = $(if ($env:SOLAR_EXPANSE_ROOT) { $env:SOLAR_EXPANSE_ROOT }
                          else { 'C:\Program Files (x86)\Steam\steamapps\common\Solar Expanse' }),
    [string]$Configuration = 'Release'
)

$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path

if (-not (Test-Path (Join-Path $GameRoot 'BepInEx\plugins'))) {
    Write-Error "BepInEx plugins folder not found under: $GameRoot`nPass -GameRoot or set SOLAR_EXPANSE_ROOT."
}

$env:SOLAR_EXPANSE_ROOT = $GameRoot
dotnet build (Join-Path $here 'src\mod') -c $Configuration --nologo -p:TargetFramework=net472
if ($LASTEXITCODE -ne 0) { Write-Error 'build failed' }

Write-Host "installed -> $GameRoot\BepInEx\plugins\SolarExpanseFleetLeaderFix\"
