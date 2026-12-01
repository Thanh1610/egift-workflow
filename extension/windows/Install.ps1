param(
    [string]$Destination = (Join-Path $env:LOCALAPPDATA 'eGift Studio'),
    [switch]$SkipDependencies,
    [switch]$NoShortcut
)

$ErrorActionPreference = 'Stop'
$payload = Join-Path $PSScriptRoot 'workspace'
$manifest = Join-Path $payload 'extension\runner.py'
if (-not (Test-Path -LiteralPath $manifest -PathType Leaf)) {
    throw 'Extract the full Windows ZIP before running Install.ps1.'
}

$python = Get-Command python.exe -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $python -and -not $SkipDependencies) {
    throw 'Install Python 3.11 or later and add python.exe to PATH, then run setup again.'
}
if ($python -and -not $SkipDependencies) {
    & $python.Source -c 'import sys; raise SystemExit(sys.version_info < (3, 11))'
    if ($LASTEXITCODE -ne 0) { throw 'Python 3.11 or later is required.' }
}

$target = [IO.Path]::GetFullPath($Destination)
if ($target -eq [IO.Path]::GetPathRoot($target)) { throw 'Choose a dedicated install folder.' }
if ($target.StartsWith("$payload\", [StringComparison]::OrdinalIgnoreCase) -or $target -eq $payload) {
    throw 'Choose a destination outside the extracted installer.'
}
New-Item -ItemType Directory -Path $target -Force | Out-Null
if ((Get-Item -LiteralPath $target).Attributes.HasFlag([IO.FileAttributes]::ReparsePoint)) {
    throw 'Choose a regular install directory.'
}
$entries = @(Get-ChildItem -LiteralPath $target -Force)
if ($entries.Count -gt 0 -and -not (Test-Path -LiteralPath (Join-Path $target '.egift-installed') -PathType Leaf)) {
    throw 'Choose an empty folder or an existing eGift Studio installation.'
}
New-Item -ItemType File -Path (Join-Path $target '.egift-installed') -Force | Out-Null
foreach ($file in Get-ChildItem -LiteralPath $payload -File -Recurse -Force) {
    $relative = $file.FullName.Substring($payload.Length + 1)
    $installed = Join-Path $target $relative
    $parent = Split-Path -Parent $installed
    New-Item -ItemType Directory -Path $parent -Force | Out-Null
    Copy-Item -LiteralPath $file.FullName -Destination $installed -Force
}
if (-not $SkipDependencies) {
    Push-Location -LiteralPath $target
    try {
        & $python.Source -m venv .egift-venv
        if ($LASTEXITCODE -ne 0) { throw 'Could not create Python environment.' }
        & .\.egift-venv\Scripts\python.exe -m pip install -r extension\windows\requirements.txt
        if ($LASTEXITCODE -ne 0) { throw 'Could not install image-processing dependencies.' }
    } finally { Pop-Location }
}
if (-not $NoShortcut) {
    $menu = [Environment]::GetFolderPath('Programs')
    if ($menu) {
        $shell = New-Object -ComObject WScript.Shell
        $shortcut = $shell.CreateShortcut((Join-Path $menu 'eGift Studio.lnk'))
        $shortcut.TargetPath = Join-Path $target 'Start-eGift.cmd'
        $shortcut.WorkingDirectory = $target
        $shortcut.Save()
    }
}
Write-Output "Installed eGift Studio at $target"
Write-Output "Start the runner with: $(Join-Path $target 'Start-eGift.cmd')"
if (-not (Get-Command codex.exe -CommandType Application -ErrorAction SilentlyContinue)) {
    Write-Output 'Install Codex CLI and run codex login before creating products.'
}
