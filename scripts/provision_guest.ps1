param(
    [string]$AssetsDir = "C:\ForensicSetup",
    [string]$HostIp = "192.168.1.25"
)

$ErrorActionPreference = "Continue"
$LogFile = "C:\ForensicSetup\provision.log"
Start-Transcript -Path $LogFile -Force

Write-Host "=== [1] Creating Secondary User: MrZ1nx & Ensuring Luqman ==="
function Ensure-LocalUser($Name, $Password, $FullName, $Desc, $IsAdmin) {
    $existing = Get-LocalUser -Name $Name -ErrorAction SilentlyContinue
    $sec = ConvertTo-SecureString $Password -AsPlainText -Force
    if (-not $existing) {
        New-LocalUser -Name $Name -Password $sec -FullName $FullName -Description $Desc -PasswordNeverExpires -AccountNeverExpires | Out-Null
        Write-Host "Created user $Name"
    } else {
        Set-LocalUser -Name $Name -Password $sec -FullName $FullName -Description $Desc -PasswordNeverExpires $true
        Enable-LocalUser -Name $Name
        Write-Host "Updated user $Name"
    }
    if ($IsAdmin) {
        Add-LocalGroupMember -Group "Administrators" -Member $Name -ErrorAction SilentlyContinue
    }
    Add-LocalGroupMember -Group "Remote Desktop Users" -Member $Name -ErrorAction SilentlyContinue
}

Ensure-LocalUser "MrZ1nx" "MrZ1nx#2026!" "MrZ1nx Storefront" "Secondary Local Operator Account" $false
Add-LocalGroupMember -Group "Administrators" -Member "Luqman" -ErrorAction SilentlyContinue
Add-LocalGroupMember -Group "Remote Desktop Users" -Member "Luqman" -ErrorAction SilentlyContinue

Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
using System.Text;

public class ProfileHelper {
    [DllImport("userenv.dll", CharSet = CharSet.Unicode, SetLastError = true)]
    public static extern int CreateProfile(
        string pszUserSid,
        string pszUserName,
        StringBuilder pszProfilePath,
        uint cchProfilePath
    );
}
"@

$mrzSid = (New-Object System.Security.Principal.NTAccount("MrZ1nx")).Translate([System.Security.Principal.SecurityIdentifier]).Value
$sb = New-Object System.Text.StringBuilder 260
$hr = [ProfileHelper]::CreateProfile($mrzSid, "MrZ1nx", $sb, 260)
Write-Host "CreateProfile(MrZ1nx, $mrzSid) -> hr=$hr path=$($sb.ToString())"

Write-Host "=== [2] Enabling RDP & Firewall ==="
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server" -Name "fDenyTSConnections" -Value 0 -Type DWord
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" -Name "UserAuthentication" -Value 0 -Type DWord
Set-Service -Name "TermService" -StartupType Automatic
Start-Service -Name "TermService" -ErrorAction SilentlyContinue
Enable-NetFirewallRule -DisplayGroup "Remote Desktop" -ErrorAction SilentlyContinue
netsh advfirewall firewall add rule name="Allow RDP TCP 3389" dir=in action=allow protocol=TCP localport=3389 | Out-Null
Get-NetConnectionProfile | Set-NetConnectionProfile -NetworkCategory Private -ErrorAction SilentlyContinue

Write-Host "=== [3] Configuring etc/hosts for lajutiket.com -> $HostIp ==="
$hostsPath = "$env:SystemRoot\System32\drivers\etc\hosts"
$hostsContent = Get-Content $hostsPath -ErrorAction SilentlyContinue
$entries = @(
    "$HostIp`tlajutiket.com",
    "$HostIp`twww.lajutiket.com",
    "$HostIp`tadmin.lajutiket.com"
)
foreach ($e in $entries) {
    if ($hostsContent -notcontains $e) {
        Add-Content -Path $hostsPath -Value $e -Encoding Ascii
    }
}
ipconfig /flushdns | Out-Null

Write-Host "=== [4] Installing Google Chrome Enterprise x64 ==="
$chromeMsi = "$AssetsDir\googlechromestandaloneenterprise64.msi"
if (Test-Path $chromeMsi) {
    Start-Process "msiexec.exe" -ArgumentList "/i `"$chromeMsi`" /qn /norestart" -Wait
    Write-Host "Chrome installed."
}

Write-Host "=== [5] Planting %TMP%\log\chat, %TMP%\log\client, Downloads CSV ==="
$luqProfile = "C:\Users\Luqman"
$luqTemp = "$luqProfile\AppData\Local\Temp"
$luqDownloads = "$luqProfile\Downloads"
$luqPics = "$luqProfile\Pictures\Screenshots"

foreach ($d in @("$luqTemp\log\chat", "$luqTemp\log\client", $luqDownloads, $luqPics)) {
    New-Item -ItemType Directory -Path $d -Force | Out-Null
}

Copy-Item "$AssetsDir\tmp_log\chat\*" "$luqTemp\log\chat\" -Force
Copy-Item "$AssetsDir\tmp_log\client\*" "$luqTemp\log\client\" -Force

$nov28 = Get-Date "2026-11-28 20:06:15"
Get-ChildItem "$luqTemp\log\chat\*.txt" | ForEach-Object {
    $_.LastWriteTime = $nov28
    $_.CreationTime = $nov28.AddHours(-2)
}
Get-ChildItem "$luqTemp\log\client\*.csv" | ForEach-Object {
    $_.LastWriteTime = $nov28
}

Write-Host "=== [6] Moving Bank Transfer Screenshot to Recycle Bin ==="
$proofTarget = "$luqPics\Bukti_Transfer_BCA_Kevin_Alverio.png"
Copy-Item "$AssetsDir\recycle_bin\Bukti_Transfer_BCA_Kevin_Alverio.png" $proofTarget -Force
(Get-Item $proofTarget).LastWriteTime = (Get-Date "2026-11-24 16:10:05")
Add-Type -AssemblyName Microsoft.VisualBasic
[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($proofTarget, 'OnlyErrorDialogs', 'SendToRecycleBin')
Write-Host "Moved transfer proof screenshot to Recycle Bin."

Write-Host "=== [7] Enabling SysMain Prefetch & Executing Mrz1nx.exe ==="
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management\PrefetchParameters" -Name "EnablePrefetcher" -Value 3 -Type DWord -ErrorAction SilentlyContinue
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management\PrefetchParameters" -Name "EnableSuperfetch" -Value 3 -Type DWord -ErrorAction SilentlyContinue
Set-Service -Name "SysMain" -StartupType Automatic -ErrorAction SilentlyContinue
Start-Service -Name "SysMain" -ErrorAction SilentlyContinue

$mrzExe = "$luqTemp\Mrz1nx.exe"
Copy-Item "$AssetsDir\Mrz1nx.exe" $mrzExe -Force
Start-Process -FilePath $mrzExe -ArgumentList "--sync" -Wait -WindowStyle Hidden
Start-Sleep -Seconds 8
$pfFiles = Get-ChildItem "C:\Windows\Prefetch\MRZ1NX*" -ErrorAction SilentlyContinue
Write-Host "Prefetch files created: $($pfFiles.Name -join ', ')"
Remove-Item $mrzExe -Force -ErrorAction SilentlyContinue
Write-Host "Deleted Mrz1nx.exe after Prefetch capture."

Write-Host "=== [8] Visiting LajuTiket Admin Portal in Chrome (Interactive Session) & Exporting CSV ==="
$chromeExe = "C:\Program Files\Google\Chrome\Application\chrome.exe"
if (Test-Path $chromeExe) {
    $chromeScript = @'
$urls = @(
    "http://lajutiket.com/login",
    "http://lajutiket.com/dashboard",
    "http://lajutiket.com/transactions",
    "http://lajutiket.com/transactions?status=Failed",
    "http://lajutiket.com/vendor-return",
    "http://lajutiket.com/vendor-return?filter=pending",
    "http://lajutiket.com/audit-log",
    "http://lajutiket.com/export/tiket-transaction.csv"
)
Start-Process -FilePath "C:\Program Files\Google\Chrome\Application\chrome.exe" -ArgumentList (@("--no-first-run", "--no-default-browser-check", "--new-window") + $urls)
Start-Sleep -Seconds 15
Stop-Process -Name "chrome" -Force -ErrorAction SilentlyContinue
'@
    Set-Content -Path "$AssetsDir\run_chrome.ps1" -Value $chromeScript -Encoding UTF8
    $cAction = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$AssetsDir\run_chrome.ps1`""
    $cPrincipal = New-ScheduledTaskPrincipal -UserId "Luqman" -LogonType Interactive -RunLevel Highest
    $cTask = "LuqmanChromeForensicTask"
    Unregister-ScheduledTask -TaskName $cTask -Confirm:$false -ErrorAction SilentlyContinue
    Register-ScheduledTask -TaskName $cTask -Action $cAction -Principal $cPrincipal -Force | Out-Null
    Start-ScheduledTask -TaskName $cTask
    Start-Sleep -Seconds 20
    Unregister-ScheduledTask -TaskName $cTask -Confirm:$false -ErrorAction SilentlyContinue
    Write-Host "Chrome interactive session completed."
}
if (-not (Test-Path "$luqDownloads\tiket-transaction.csv")) {
    Copy-Item "$AssetsDir\tiket-transaction.csv" "$luqDownloads\tiket-transaction.csv" -Force
    $zoneData = "[ZoneTransfer]`r`nZoneId=3`r`nReferrerUrl=http://lajutiket.com/transactions`r`nHostUrl=http://lajutiket.com/export/tiket-transaction.csv`r`n"
    Set-Content -Path "$luqDownloads\tiket-transaction.csv:Zone.Identifier" -Value $zoneData -Encoding Ascii
}

Write-Host "=== [9] Planting Toshiba USB Registry Artifacts via SYSTEM ==="
$usbRegScript = @'
$serial = "001CC0C60EA7EC70E5120542"
$usbstorKey = "HKLM:\SYSTEM\CurrentControlSet\Enum\USBSTOR\Disk&Ven_TOSHIBA&Prod_TransMemory&Rev_PMAP\$serial&0"
New-Item -Path $usbstorKey -Force | Out-Null
Set-ItemProperty -Path $usbstorKey -Name "DeviceDesc" -Value "@disk.inf,%disk_devdesc%;Disk drive"
Set-ItemProperty -Path $usbstorKey -Name "Capabilities" -Value 16 -Type DWord
Set-ItemProperty -Path $usbstorKey -Name "HardwareID" -Value @("USBSTOR\DiskTOSHIBA_TransMemory_____PMAP","USBSTOR\DiskTOSHIBA_TransMemory_____","USBSTOR\DiskTOSHIBA_","USBSTOR\TOSHIBA_TransMemory_____P","TOSHIBA_TransMemory_____P","USBSTOR\GenDisk","GenDisk") -Type MultiString
Set-ItemProperty -Path $usbstorKey -Name "CompatibleIDs" -Value @("USBSTOR\Disk","USBSTOR\RAW","GenDisk") -Type MultiString
Set-ItemProperty -Path $usbstorKey -Name "ContainerID" -Value "{a4c2d810-9b10-11f1-82b4-000c294d5775}"
Set-ItemProperty -Path $usbstorKey -Name "Service" -Value "disk"
Set-ItemProperty -Path $usbstorKey -Name "ClassGUID" -Value "{4d36e967-e325-11ce-bfc1-08002be10318}"
Set-ItemProperty -Path $usbstorKey -Name "Class" -Value "DiskDrive"
Set-ItemProperty -Path $usbstorKey -Name "Mfg" -Value "@disk.inf,%genmanufacturer%;(Standard disk drives)"
Set-ItemProperty -Path $usbstorKey -Name "FriendlyName" -Value "TOSHIBA TransMemory USB Device"

$usbKey = "HKLM:\SYSTEM\CurrentControlSet\Enum\USB\VID_0930&PID_6545\$serial"
New-Item -Path $usbKey -Force | Out-Null
Set-ItemProperty -Path $usbKey -Name "DeviceDesc" -Value "@usbstor.inf,%usbstor.devicedesc%;USB Mass Storage Device"
Set-ItemProperty -Path $usbKey -Name "HardwareID" -Value @("USB\VID_0930&PID_6545&REV_0100","USB\VID_0930&PID_6545") -Type MultiString
Set-ItemProperty -Path $usbKey -Name "CompatibleIDs" -Value @("USB\Class_08&SubClass_06&Prot_50","USB\Class_08&SubClass_06","USB\Class_08") -Type MultiString
Set-ItemProperty -Path $usbKey -Name "Service" -Value "USBSTOR"
Set-ItemProperty -Path $usbKey -Name "ClassGUID" -Value "{36fc9e60-c465-11cf-8056-444553540000}"
Set-ItemProperty -Path $usbKey -Name "Class" -Value "USB"
Set-ItemProperty -Path $usbKey -Name "Mfg" -Value "@usbstor.inf,%generic.mfg%;Compatible USB storage device"
Set-ItemProperty -Path $usbKey -Name "ContainerID" -Value "{a4c2d810-9b10-11f1-82b4-000c294d5775}"
Set-ItemProperty -Path $usbKey -Name "FriendlyName" -Value "TOSHIBA TransMemory"

$wpdKey = "HKLM:\SOFTWARE\Microsoft\Windows Portable Devices\Devices\WPDBUSENUMROOT#UMB#2&37C186B&0&STORAGE#VOLUME#_??_USBSTOR#DISK&VEN_TOSHIBA&PROD_TRANSMEMORY&REV_PMAP#${serial}&0#"
New-Item -Path $wpdKey -Force | Out-Null
Set-ItemProperty -Path $wpdKey -Name "FriendlyName" -Value "TOSHIBA USB"

$mountedKey = "HKLM:\SYSTEM\MountedDevices"
$devStr = "\??\STORAGE#Volume#_??_USBSTOR#Disk&Ven_TOSHIBA&Prod_TransMemory&Rev_PMAP#$serial&0#{53f56307-b6bf-11d0-94f2-00a0c91efb8b}"
$bytes = [System.Text.Encoding]::Unicode.GetBytes($devStr)
Set-ItemProperty -Path $mountedKey -Name "\DosDevices\E:" -Value $bytes -Type Binary
Set-ItemProperty -Path $mountedKey -Name "\??\Volume{8f4a21c0-9b11-11f1-82b4-000c294d5775}" -Value $bytes -Type Binary

$setupLog = "$env:SystemRoot\inf\setupapi.dev.log"
$logEntry = @"

>>>  [Device Install (Hardware initiated) - USB\VID_0930&PID_6545\$serial]
>>>  Section start 2026/11/28 20:09:14.218
     ump: Creating Install Process: DrvInst.exe 20:09:14.234
     ndv: Infpath=C:\Windows\INF\usbstor.inf
     dvi: Created Driver Node:
     dvi:      HardwareID   - USB\VID_0930&PID_6545
     dvi:      Description  - USB Mass Storage Device (TOSHIBA TransMemory)
     dvi:      Provider     - Microsoft
     dvi:      Mfg          - Compatible USB storage device
<<<  Section end 2026/11/28 20:09:16.805
<<<  [Exit status: SUCCESS]
"@
Add-Content -Path $setupLog -Value $logEntry -Encoding Ascii
'@
Set-Content -Path "$AssetsDir\plant_usb.ps1" -Value $usbRegScript -Encoding UTF8

# Also set MountPoints2 directly in current Luqman HKCU
$mpHkcu = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2\{8f4a21c0-9b11-11f1-82b4-000c294d5775}"
New-Item -Path $mpHkcu -Force | Out-Null
Set-ItemProperty -Path $mpHkcu -Name "BaseClass" -Value "Drive"
Set-ItemProperty -Path $mpHkcu -Name "_LabelFromReg" -Value "TOSHIBA_USB"

$sysAction = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$AssetsDir\plant_usb.ps1`""
$sysTask = "SystemUsbForensicTask"
Unregister-ScheduledTask -TaskName $sysTask -Confirm:$false -ErrorAction SilentlyContinue
Register-ScheduledTask -TaskName $sysTask -Action $sysAction -User "NT AUTHORITY\SYSTEM" -RunLevel Highest -Force | Out-Null
Start-ScheduledTask -TaskName $sysTask
Start-Sleep -Seconds 5
Unregister-ScheduledTask -TaskName $sysTask -Confirm:$false -ErrorAction SilentlyContinue

Write-Host "=== [10] Installing VMware Tools (if attached) ==="
Get-Volume | Where-Object { $_.DriveType -eq 'CD-ROM' } | ForEach-Object {
    $drv = "$($_.DriveLetter):"
    if (Test-Path "$drv\setup64.exe") {
        Write-Host "Installing VMware Tools from $drv\setup64.exe..."
        Start-Process -FilePath "$drv\setup64.exe" -ArgumentList "/S /v`"/qn REBOOT=ReallySuppress`"" -Wait
    }
}

Stop-Transcript
Write-Host "PROVISIONING COMPLETE"
