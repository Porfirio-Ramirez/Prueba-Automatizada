# test/test_completar_tarea.py
from base import BaseTest
from selenium.webdriver.common.by import By
import time

class TestCompletarTarea(BaseTest):

    def test_marcar_como_completada(self):
        # *** ELIMINADA: self.setup() ***

        # Crear una tarea primero
        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        input_box.send_keys("Tarea para completar")
        btn_agregar.click()
        time.sleep(1)

        # Marcar como completada
        # Localizador corregido para el checkbox de la lista
        checkbox = self.driver.find_element(By.CSS_SELECTOR, "#taskList li input[type='checkbox']")
        checkbox.click()
        time.sleep(1)

        self.screenshot("completar_tarea", "completada")

        # Localizador corregido para la tarea li
        li = self.driver.find_element(By.CSS_SELECTOR, "#taskList li")
        assert "completed" in li.get_attribute("class"), "La tarea no se marcó como completada"

        # *** ELIMINADA: self.teardown() ***

    def test_no_marcar_sin_tareas(self):
        # *** ELIMINADA: self.setup() ***

        # Intentar encontrar un checkbox sin tareas creadas
        checkboxes = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li input[type='checkbox']")
        self.screenshot("completar_tarea", "sin_tareas")

        assert len(checkboxes) == 0, "No deberían existir checkboxes si no hay tareas"

        # *** ELIMINADA: self.teardown() ***

    def test_marcar_y_desmarcar(self):
        # *** ELIMINADA: self.setup() ***

        # Crear una tarea
        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        input_box.send_keys("Tarea toggle")
        btn_agregar.click()
        time.sleep(1)

        # Localizamos el checkbox por primera vez
        checkbox = self.driver.find_element(By.CSS_SELECTOR, "#taskList li input[type='checkbox']")

        # Marcar (Primer clic)
        checkbox.click()
        time.sleep(1)
        self.screenshot("completar_tarea", "marcar")

        # -------------------------------------------------------------------
        # --- CORRECCIÓN: RE-LOCALIZACIÓN DEL ELEMENTO (Stale Element) ---
        # -------------------------------------------------------------------
        # La referencia 'checkbox' anterior es obsoleta. Debemos encontrarla de nuevo.
        checkbox = self.driver.find_element(By.CSS_SELECTOR, "#taskList li input[type='checkbox']")

        # Desmarcar (Segundo clic)
        checkbox.click()
        time.sleep(1)
        self.screenshot("completar_tarea", "desmarcar")
        # -------------------------------------------------------------------

        li = self.driver.find_element(By.CSS_SELECTOR, "#taskList li")

        assert "completed" not in li.get_attribute("class"), "La tarea no se desmarcó correctamente"
        # *** ELIMINADA: self.teardown() ***