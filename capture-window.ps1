param([string]$Exe,[string]$Output)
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
$process=Start-Process -FilePath $Exe -WorkingDirectory (Split-Path $Exe) -PassThru
try {
 $handle=[IntPtr]::Zero
 for($i=0;$i -lt 40;$i++){
  Start-Sleep -Milliseconds 250
  $process.Refresh()
  $handle=$process.MainWindowHandle
  if($handle -ne [IntPtr]::Zero){break}
 }
 if($handle -eq [IntPtr]::Zero){throw 'No application window found'}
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
 if(-not $process.HasExited){$process.CloseMainWindow()|Out-Null}
}
