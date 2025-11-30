# base_test.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import os

class BaseTest:

    def setup_method(self, method):
        """Se ejecuta ANTES de cada test (Setup)."""
        # Usamos ChromeDriverManager para manejar el driver automáticamente
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        
        # NOTA: La ruta debe ser CORRECTA en tu entorno
        app_path = r"C:\Users\DELL 5490\Documents\Carpeta web\Todo_list\App\index.html"
        self.driver.get(f"file:///{app_path}") 
        self.driver.maximize_window()
        time.sleep(1)

    def teardown_method(self, method):
        """Se ejecuta DESPUÉS de cada test (Teardown)."""
        time.sleep(1)
        self.driver.quit()

    def screenshot(self, folder, name):
        """Genera capturas y crea carpetas automáticamente."""
        path_folder = f"screenshots/{folder}"
        os.makedirs(path_folder, exist_ok=True)
        path = f"{path_folder}/{name}.png"
        self.driver.save_screenshot(path)