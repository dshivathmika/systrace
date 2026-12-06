$desktop = [Environment]::GetFolderPath('Desktop')
$wsh = New-Object -ComObject WScript.Shell
$shortcut = $wsh.CreateShortcut("$desktop\SysTrace.lnk")
$shortcut.TargetPath = "$PSScriptRoot\dist\SysTrace\SysTrace.exe"
$shortcut.WorkingDirectory = "$PSScriptRoot\dist\SysTrace"
$shortcut.IconLocation = "$PSScriptRoot\dist\SysTrace\SysTrace.exe,0"
$shortcut.Description = "SysTrace - Windows Activity Tracker"
$shortcut.Save()

# Also create shortcut in the project root
$rootShortcut = $wsh.CreateShortcut("$PSScriptRoot\SysTrace.lnk")
$rootShortcut.TargetPath = "$PSScriptRoot\dist\SysTrace\SysTrace.exe"
$rootShortcut.WorkingDirectory = "$PSScriptRoot\dist\SysTrace"
$rootShortcut.IconLocation = "$PSScriptRoot\dist\SysTrace\SysTrace.exe,0"
$rootShortcut.Description = "SysTrace - Windows Activity Tracker"
$rootShortcut.Save()

Write-Output "Shortcuts created successfully on Desktop and Project Root."
