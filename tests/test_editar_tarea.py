# tests/test_editar_tarea.py
from base import BaseTest
from selenium.webdriver.common.by import By
import time


class TestEditarTarea(BaseTest):

    def test_editar_tarea(self):
        # *** ELIMINADA: self.setup() ***

        # Crear tarea
        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        input_box.send_keys("Tarea original")
        btn_agregar.click()
        time.sleep(1)

        # Editar tarea (el span es el elemento editable)
        span = self.driver.find_element(By.CSS_SELECTOR, "#taskList li span")
        
        # CORRECCIÓN CLAVE: Activar el modo de edición. 
        # Esto prepara la app para guardar el cambio en el 'blur'.
        span.click() 
        
        # Usamos execute_script para simular la edición de contenido
        self.driver.execute_script("arguments[0].textContent='Tarea editada';", span)
        
        # Clic fuera para simular el evento 'blur' que guarda el cambio
        self.driver.find_element(By.TAG_NAME, "body").click() 
        time.sleep(1)

        self.screenshot("editar_tarea", "editada")
        
        # CORRECCIÓN: Re-localizar 'span' después de la modificación del DOM
        span = self.driver.find_element(By.CSS_SELECTOR, "#taskList li span")
        
        assert "Tarea editada" in span.text, "La tarea no se editó correctamente"

        # *** ELIMINADA: self.teardown() ***

    def test_editar_tarea_vacia(self):
        # *** ELIMINADA: self.setup() ***

        # Crear tarea
        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        input_box.send_keys("Texto inicial")
        btn_agregar.click()
        time.sleep(1)

        span = self.driver.find_element(By.CSS_SELECTOR, "#taskList li span")
        original_text = span.text
        
        # Activar edición para que el script sepa que debe revertir el cambio
        span.click() 

        # Intentar borrar texto completamente
        self.driver.execute_script("arguments[0].textContent='';", span)
        
        # Clic fuera para forzar el guardado (que debería preservar el texto original)
        self.driver.find_element(By.TAG_NAME, "body").click()
        time.sleep(1)

        self.screenshot("editar_tarea", "vacia")
        
        # CORRECCIÓN: Re-localizar 'span' después de la modificación del DOM
        span = self.driver.find_element(By.CSS_SELECTOR, "#taskList li span")
        
        # El script.js evita que quede vacío, así que debe volver al original
        assert span.text == original_text, "La tarea no debe quedar vacía, debe conservar el texto original."

        # *** ELIMINADA: self.teardown() ***

    def test_editar_sin_cambios(self):
        # *** ELIMINADA: self.setup() ***

        # Crear tarea
        input_box = self.driver.find_element(By.ID, "taskInput") # ID Corregido
        btn_agregar = self.driver.find_element(By.ID, "addTaskBtn") # ID Corregido

        input_box.send_keys("Sin cambios")
        btn_agregar.click()
        time.sleep(1)

        span = self.driver.find_element(By.CSS_SELECTOR, "#taskList li span")
        original = span.text

        # Simular activar y desactivar la edición sin cambiar el texto
        span.click() # Enfocar
        self.driver.find_element(By.TAG_NAME, "body").click() # Blur (Guardar)
        time.sleep(1)

        self.screenshot("editar_tarea", "sin_cambios")
        
        # CORRECCIÓN: Re-localizar 'span' después de la modificación del DOM
        span = self.driver.find_element(By.CSS_SELECTOR, "#taskList li span")

        assert span.text == original, "El texto no debería cambiar"

        # *** ELIMINADA: self.teardown() ***