import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import os

# Integración con pytest-html para adjuntar screenshots
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Ejecutamos solo cuando una prueba falla
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_dir = "screenshots_test"
            os.makedirs(screenshot_dir, exist_ok=True)

            file_name = os.path.join(screenshot_dir, f"{item.name}.png")
            driver.save_screenshot(file_name)

            if file_name:
                # Adjuntar la imagen al reporte HTML
                extra = getattr(report, "extra", [])
                extra.append(pytest.html.extras.image(file_name))
                report.extra = extra


@pytest.fixture
def driver():
    # Opciones de Chrome
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")

    # Inicializar navegador
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()),
                              options=chrome_options)

    yield driver  # → ENTREGAR navegador al test

    driver.quit()  # → CERRAR navegador después del test
