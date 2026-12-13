# Crea (o quita, con -Quitar) la tarea de Windows que sincroniza Santimarín SL con la nube cada 30 minutos.
param([switch]$Quitar)

$ErrorActionPreference = "Stop"
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$nombre = "Santimarin SL - Sincronizar con la nube"

if ($Quitar) {
    Unregister-ScheduledTask -TaskName $nombre -Confirm:$false -ErrorAction SilentlyContinue
    Write-Host "Tarea eliminada."
    exit 0
}

$pyw = Join-Path $env:LOCALAPPDATA "Programs\Python\Python312\pythonw.exe"
$inicio = (Get-Date).Date.AddMinutes(5)
$trig = New-ScheduledTaskTrigger -Once -At $inicio -RepetitionInterval (New-TimeSpan -Minutes 30)
$alEntrar = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 10) -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited
$act = New-ScheduledTaskAction -Execute $pyw -Argument "`"$dir\sincronizar.py`"" -WorkingDirectory $dir
Register-ScheduledTask -TaskName $nombre -Action $act -Trigger @($trig, $alEntrar) -Settings $settings -Principal $principal -Force | Out-Null

Write-Host "Listo: Santimarín SL se sincroniza con la nube cada 30 minutos y al iniciar sesión."
