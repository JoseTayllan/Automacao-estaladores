import sys, os, time, pyautogui

pyautogui.FAILSAFE = True

# Função para localizar arquivos empacotados com PyInstaller
def resource_path(relative_path):
    """Pega o caminho correto para recurso, seja em dev ou no .exe empacotado"""
    if hasattr(sys, "_MEIPASS"):  # quando rodando empacotado
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

def wait_and_click(image, timeout=60, confidence=0.7):
    img_path = resource_path(image)
    start = time.time()
    while time.time() - start < timeout:
        pos = pyautogui.locateCenterOnScreen(img_path, confidence=confidence)
        if pos:
            pyautogui.moveTo(pos)
            pyautogui.click()
            return True
        time.sleep(0.5)
    raise Exception(f"Imagem não encontrada: {image}")

def main():
    print(">>> Automação GUI para instalador Foxit iniciada...")
    time.sleep(5)  # Tempo para o usuário focar a janela correta
    wait_and_click("imgs/licenca.png")
    wait_and_click("imgs/image.png")
    
 
    print(">>> Automação concluída!")

if __name__ == "__main__":
    main()
