# test/test_filtrar_tarea.py
from base import BaseTest
from selenium.webdriver.common.by import By
import time


class TestFiltrarTarea(BaseTest):

    def test_filtrar_tareas(self):
        # *** ELIMINADA: self.setup() ***

        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        # Crear 3 tareas
        input_box.send_keys("Tarea 1 (Pendiente)")
        btn_agregar.click()
        time.sleep(0.5)

        input_box.send_keys("Tarea 2 (Completada)")
        btn_agregar.click()
        time.sleep(0.5)

        input_box.send_keys("Tarea 3 (Pendiente)")
        btn_agregar.click()
        time.sleep(0.5)

        # Completar la segunda (índice 1, ya que empieza en 0)
        checkboxes = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li input[type='checkbox']")
        checkboxes[1].click()
        time.sleep(1)

        # ---- FILTRO: Pendientes (data-filter="pending") ----
        btn_pendientes = self.driver.find_element(By.CSS_SELECTOR, "button[data-filter='pending']")
        btn_pendientes.click()
        time.sleep(1)

        self.screenshot("filtrar_tarea", "pendientes")

        # Buscamos todas las tareas visibles (la aplicación las oculta, no las elimina)
        # Contamos los elementos <li>
        pendientes = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li:not(.completed)")
        assert len(pendientes) == 2, "Las tareas pendientes visibles deben ser 2"

        # ---- FILTRO: Completadas (data-filter="completed") ----
        btn_completadas = self.driver.find_element(By.CSS_SELECTOR, "button[data-filter='completed']")
        btn_completadas.click()
        time.sleep(1)

        self.screenshot("filtrar_tarea", "completadas")

        # Contamos las tareas que tienen la clase 'completed'
        completadas = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li.completed")
        assert len(completadas) == 1, "Debe haber 1 tarea completada visible"

        # ---- FILTRO: Todas (data-filter="all") ----
        btn_todas = self.driver.find_element(By.CSS_SELECTOR, "button[data-filter='all']")
        btn_todas.click()
        time.sleep(1)

        self.screenshot("filtrar_tarea", "todas")

        todas = self.driver.find_elements(By.CSS_SELECTOR, "#taskList li")
        assert len(todas) == 3, "Deben mostrarse las 3 tareas"

        # *** ELIMINADA: self.teardown() ***