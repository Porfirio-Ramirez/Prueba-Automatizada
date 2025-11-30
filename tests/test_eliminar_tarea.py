# test/test_eliminar_tarea.py
from base import BaseTest
from selenium.webdriver.common.by import By
import time


class TestEliminarTarea(BaseTest):

    def test_eliminar_tarea(self):
        # *** ELIMINADA: self.setup() ***

        # Crear tarea
        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        input_box.send_keys("Tarea a eliminar")
        btn_agregar.click()
        time.sleep(1)

        # Localizador corregido para el botón de eliminar (el 🗑️)
        delete_btn = self.driver.find_element(By.CSS_SELECTOR, "#taskList li button.delete")
        delete_btn.click()
        time.sleep(1)

        self.screenshot("eliminar_tarea", "eliminada")

        tareas = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li")
        assert len(tareas) == 0, "La tarea no fue eliminada"

        # *** ELIMINADA: self.teardown() ***

    def test_eliminar_sin_tareas(self):
        # *** ELIMINADA: self.setup() ***

        # Verificar que no existan tareas antes
        tareas = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li")

        self.screenshot("eliminar_tarea", "sin_tareas")

        assert len(tareas) == 0, "No debería haber tareas para eliminar"

        # *** ELIMINADA: self.teardown() ***

    def test_eliminar_ultima_tarea(self):
        # *** ELIMINADA: self.setup() ***

        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        # Crear exactamente una tarea
        input_box.send_keys("Última tarea")
        btn_agregar.click()
        time.sleep(1)

        # Localizador corregido para el botón de eliminar (el 🗑️)
        delete_btn = self.driver.find_element(By.CSS_SELECTOR, "#taskList li button.delete")
        delete_btn.click()
        time.sleep(1)

        self.screenshot("eliminar_tarea", "ultima_eliminada")

        tareas = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li")
        assert len(tareas) == 0, "La última tarea no se eliminó correctamente"

        # *** ELIMINADA: self.teardown() ***