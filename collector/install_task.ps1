# Creates a Windows scheduled task that runs PriceWatch once a day at 09:30 and at log-in if it missed the time.
# Run once: right-click this file > "Run with PowerShell". To remove later: Unregister-ScheduledTask -TaskName PriceWatch -Confirm:$false
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$action = New-ScheduledTaskAction -Execute (Join-Path $dir "run_pricewatch.bat") -WorkingDirectory $dir
$daily = New-ScheduledTaskTrigger -Daily -At 9:30AM
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 30)
Register-ScheduledTask -TaskName "PriceWatch" -Action $action -Trigger @($daily) -Settings $settings -Description "UK supermarket meat and fish price watch. Reads public pages once a day, sends Telegram alerts. No logins, no orders." -Force | Out-Null
Write-Host "Done. Task 'PriceWatch' created (daily 09:30, runs as soon as possible if the PC was off). Test it now: Start-ScheduledTask -TaskName PriceWatch"
Read-Host "Press Enter to close"
