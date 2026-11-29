# SpesenSnap – Backup-Ritual (Schritt 2.6) als ein Befehl
# Voraussetzung: Power Platform CLI (https://aka.ms/PowerPlatformCLI) und einmalig:
#   pac auth create --environment https://<deine-org>.crm4.dynamics.com
# Aufruf aus dem Repo-Ordner:  .\scripts\backup.ps1  [-Commit]

param([switch]$Commit)

$ErrorActionPreference = "Stop"
$solution = "SpesenSnap"
$stamp    = Get-Date -Format "yyyy-MM-dd_HHmm"
$zip      = "solution/${solution}_$stamp.zip"

Write-Host "Exportiere Lösung $solution (nicht verwaltet) ..."
pac solution export --name $solution --path $zip --overwrite

Write-Host "Entpacke nach solution/src für lesbare Git-Diffs ..."
pac solution unpack --zipfile $zip --folder "solution/src" --allowDelete --allowWrite

# Sicherheitscheck: keine Schlüssel oder Geheimnisse committen
$hits = Select-String -Path "solution/src/**/*" -Pattern "api[-_]?key|secret|password|Bearer " -SimpleMatch:$false -ErrorAction SilentlyContinue
if ($hits) {
    Write-Warning "Möglicher Geheimnis-Treffer gefunden – bitte prüfen, bevor du committest:"
    $hits | Select-Object -First 10 | ForEach-Object { Write-Warning $_.ToString() }
    exit 1
}

if ($Commit) {
    git add solution
    git commit -m "Backup Lösung $solution ($stamp)"
    Write-Host "Commit erstellt. Push mit: git push"
}
Write-Host "Fertig: $zip"
