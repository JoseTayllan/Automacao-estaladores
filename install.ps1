# Caminho da pasta X
$Desktop = [Environment]::GetFolderPath("Desktop")
$Folder  = Join-Path $Desktop "X"

$Installer = Join-Path $Folder "FoxitPDFReader20252_L10N_Setup_Prom_x64.exe"
$GuiExe    = Join-Path $Folder "foxit_gui.exe"

Write-Host "==> Iniciando instalação do Foxit Reader..."

# 1) Inicia o instalador
if (Test-Path $Installer) {
    Start-Process -FilePath $Installer | Out-Null
    Write-Host "==> Instalador iniciado."
} else {
    Write-Host "❌ Instalador não encontrado: $Installer"
    exit 1
}

# 2) Aguarda a tela abrir
Write-Host "==> Aguardando 4 segundos para abrir a tela do instalador..."
Start-Sleep -Seconds 4

# 3) Executa o PyAutoGUI empacotado
if (Test-Path $GuiExe) {
    Write-Host "==> Chamando automação GUI..."
    & $GuiExe   # <--- aqui a diferença
    Write-Host "==> Automação GUI finalizada."
} else {
    Write-Host "❌ Automação GUI não encontrada: $GuiExe"
    exit 1
}
