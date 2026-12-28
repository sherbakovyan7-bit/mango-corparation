param([string]$Exe,[string]$Output,[switch]$CleanProfile,[int]$DelaySeconds=2)
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;
public class CatalogWindow {
 [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left,Top,Right,Bottom; }
 [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h,out RECT r);
 [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h,IntPtr dc,uint flags);
}
'@
$oldAppData=$env:APPDATA
$oldLocalAppData=$env:LOCALAPPDATA
if($CleanProfile){
 $profileRoot=Join-Path 'C:\Users\Yan\AppData\Local\Temp\opencode' ('catalog-profile-'+[guid]::NewGuid())
 New-Item -ItemType Directory -Path "$profileRoot\Roaming","$profileRoot\Local" -Force | Out-Null
 $env:APPDATA="$profileRoot\Roaming"
 $env:LOCALAPPDATA="$profileRoot\Local"
}
$started=Get-Date
try {$process=Start-Process -FilePath $Exe -WorkingDirectory (Split-Path $Exe) -PassThru}
finally {$env:APPDATA=$oldAppData;$env:LOCALAPPDATA=$oldLocalAppData}
$windowProcess=$process
try {
 $handle=[IntPtr]::Zero
  for($i=0;$i -lt 160;$i++){
  Start-Sleep -Milliseconds 250
  $process.Refresh()
  $handle=$process.MainWindowHandle
  if($handle -eq [IntPtr]::Zero){
   $candidate=Get-Process -Name $process.ProcessName -ErrorAction SilentlyContinue | Where-Object {$_.StartTime -ge $started.AddSeconds(-1) -and $_.MainWindowHandle -ne [IntPtr]::Zero} | Select-Object -First 1
   if($candidate){$windowProcess=$candidate;$handle=$candidate.MainWindowHandle}
  }
  if($handle -ne [IntPtr]::Zero){break}
 }
 if($handle -eq [IntPtr]::Zero){throw 'No application window found'}
 Start-Sleep -Seconds $DelaySeconds
 $rect=New-Object CatalogWindow+RECT
 [CatalogWindow]::GetWindowRect($handle,[ref]$rect)|Out-Null
 $bitmap=New-Object System.Drawing.Bitmap(($rect.Right-$rect.Left),($rect.Bottom-$rect.Top))
 $graphics=[System.Drawing.Graphics]::FromImage($bitmap)
 $dc=$graphics.GetHdc()
 try {if(-not [CatalogWindow]::PrintWindow($handle,$dc,2)){throw 'Window capture failed'}}
 finally {$graphics.ReleaseHdc($dc)}
 $bitmap.Save($Output,[System.Drawing.Imaging.ImageFormat]::Png)
 $graphics.Dispose()
 $bitmap.Dispose()
} finally {
 if(-not $windowProcess.HasExited){$windowProcess.CloseMainWindow()|Out-Null}
}
