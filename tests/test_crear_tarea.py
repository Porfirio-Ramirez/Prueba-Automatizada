# test/test_crear_tarea.py
from base import BaseTest
from selenium.webdriver.common.by import By
# Asegúrate de tener solo 'NoAlertPresentException' si usas el bloque try/except:
from selenium.common.exceptions import NoAlertPresentException 
import time


class TestCrearTarea(BaseTest):

    def test_crear_tarea_correcta(self):
        # *** ELIMINADA: self.setup() ***

        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        input_box.send_keys("Tarea de prueba Selenium")
        btn_agregar.click()

        time.sleep(1)
        self.screenshot("crear_tarea", "correcta")

        # El tag <li> es el que representa cada tarea en la lista <ul>
        tareas = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li")
        assert len(tareas) > 0, "No se creó la tarea"

        # *** ELIMINADA: self.teardown() ***

    def test_crear_tarea_vacia(self):
        # *** ELIMINADA: self.setup() ***
        
        # Enviar el input vacío y hacer clic
        task_input = self.driver.find_element(By.ID, "taskInput")
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn")
        
        task_input.send_keys("")
        btn_agregar.click()

        time.sleep(1)
        
        # --- CORRECCIÓN: MANEJO DE ALERTA ---
        try:
            # 1. Intentar cambiar el foco a la alerta
            alert = self.driver.switch_to.alert
            
            # 2. Verificar texto (Opcional, pero bueno) y aceptar
            print(f"Alerta detectada: {alert.text}")
            assert "Por favor escribe una tarea válida" in alert.text, "El mensaje de alerta no es el esperado."
            
            # 3. Aceptar (cerrar) la alerta. Esto resuelve el UnexpectedAlertPresentException.
            alert.accept() 
        except NoAlertPresentException:
            # Si no hay alerta, el test debe fallar.
            assert False, "Fallo: No se presentó la alerta de tarea vacía esperada."
        # -------------------------------------------------------------------

        self.screenshot("crear_tarea", "vacia") # Ahora puede tomar la captura

        # Verificar que no se creó ninguna tarea
        tareas = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li")
        assert len(tareas) == 0, "Debió rechazar la tarea vacía y no crear ninguna."

        # *** ELIMINADA: self.teardown() ***

    def test_crear_tarea_larga(self):
        # *** ELIMINADA: self.setup() ***

        texto = "X" * 300
        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        input_box.send_keys(texto)
        btn_agregar.click()

        time.sleep(1)
        self.screenshot("crear_tarea", "larga")

        tareas = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li")
        assert len(tareas) > 0, "No aceptó tarea larga"

        # *** ELIMINADA: self.teardown() ***