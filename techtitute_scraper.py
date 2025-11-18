#!/usr/bin/env python3
"""
TECH Universidad - Web Scraper y Descargador de PDFs
Este script automatiza el inicio de sesión en el campus virtual de TECH Universidad
y permite descargar PDFs de la carrera.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import os


class TechTituteScaper:
    def __init__(self, usuario, password, download_path=None):
        """
        Inicializa el scraper de TECH Universidad

        Args:
            usuario (str): Usuario para iniciar sesión
            password (str): Contraseña para iniciar sesión
            download_path (str): Ruta donde se descargarán los PDFs
        """
        self.usuario = usuario
        self.password = password
        self.login_url = "https://www.techtitute.com/campus-in/FLIIdentificarse.aspx?ITError=0"

        # Configurar ruta de descarga
        if download_path is None:
            self.download_path = os.path.join(os.getcwd(), "descargas_tech")
        else:
            self.download_path = download_path

        # Crear carpeta de descargas si no existe
        os.makedirs(self.download_path, exist_ok=True)

        # Configurar Chrome
        self.driver = None
        self._setup_driver()

    def _setup_driver(self):
        """Configura el driver de Chrome con las opciones necesarias"""
        chrome_options = Options()

        # Configuración de descarga automática
        prefs = {
            "download.default_directory": self.download_path,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "plugins.always_open_pdf_externally": True,  # Descargar PDFs en lugar de abrirlos
            "profile.default_content_settings.popups": 0,
        }
        chrome_options.add_experimental_option("prefs", prefs)

        # Opcional: descomentar para modo headless (sin interfaz gráfica)
        # chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")

        # Inicializar driver
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 20)

    def login(self):
        """
        Realiza el inicio de sesión en TECH Universidad

        Returns:
            bool: True si el login fue exitoso, False en caso contrario
        """
        try:
            print(f"[INFO] Accediendo a {self.login_url}")
            self.driver.get(self.login_url)

            # Esperar a que la página cargue
            time.sleep(2)

            print("[INFO] Buscando campos de inicio de sesión...")

            # Buscar el campo de usuario
            # Nota: Es posible que necesitemos ajustar los selectores según la estructura del sitio
            try:
                # Intentar diferentes selectores comunes para campos de login
                usuario_field = None
                password_field = None

                # Intentar por ID
                try:
                    usuario_field = self.driver.find_element(By.ID, "txtUsuario")
                except NoSuchElementException:
                    pass

                # Si no se encuentra por ID, intentar por name
                if usuario_field is None:
                    try:
                        usuario_field = self.driver.find_element(By.NAME, "txtUsuario")
                    except NoSuchElementException:
                        pass

                # Si aún no se encuentra, buscar por tipo de input
                if usuario_field is None:
                    inputs = self.driver.find_elements(By.TAG_NAME, "input")
                    for inp in inputs:
                        input_type = inp.get_attribute("type")
                        if input_type == "text" or input_type == "tel" or input_type == "number":
                            usuario_field = inp
                            break

                if usuario_field is None:
                    raise Exception("No se pudo encontrar el campo de usuario")

                # Buscar campo de contraseña
                try:
                    password_field = self.driver.find_element(By.ID, "txtClave")
                except NoSuchElementException:
                    try:
                        password_field = self.driver.find_element(By.NAME, "txtClave")
                    except NoSuchElementException:
                        password_field = self.driver.find_element(By.CSS_SELECTOR, "input[type='password']")

                print(f"[INFO] Ingresando credenciales...")
                usuario_field.clear()
                usuario_field.send_keys(self.usuario)

                password_field.clear()
                password_field.send_keys(self.password)

                # Buscar botón de login
                login_button = None
                try:
                    # Intentar por ID común
                    login_button = self.driver.find_element(By.ID, "btnAceptar")
                except NoSuchElementException:
                    try:
                        # Intentar por tipo submit
                        login_button = self.driver.find_element(By.CSS_SELECTOR, "input[type='submit']")
                    except NoSuchElementException:
                        # Buscar botón por texto
                        buttons = self.driver.find_elements(By.TAG_NAME, "button")
                        for btn in buttons:
                            if "entrar" in btn.text.lower() or "login" in btn.text.lower() or "aceptar" in btn.text.lower():
                                login_button = btn
                                break

                if login_button:
                    print("[INFO] Haciendo clic en el botón de inicio de sesión...")
                    login_button.click()
                else:
                    raise Exception("No se pudo encontrar el botón de login")

                # Esperar a que la página cambie después del login
                time.sleep(5)

                # Verificar si el login fue exitoso
                current_url = self.driver.current_url
                print(f"[INFO] URL actual después del login: {current_url}")

                # Si seguimos en la página de login, probablemente falló
                if "FLIIdentificarse" in current_url:
                    print("[ERROR] Parece que el login no fue exitoso. Verifica las credenciales.")
                    return False

                print("[SUCCESS] ¡Inicio de sesión exitoso!")
                return True

            except Exception as e:
                print(f"[ERROR] Error durante el login: {str(e)}")
                print("[INFO] Guardando captura de pantalla para debug...")
                self.driver.save_screenshot("login_error.png")
                return False

        except Exception as e:
            print(f"[ERROR] Error al acceder a la página de login: {str(e)}")
            return False

    def navegar_a_url(self, url):
        """
        Navega a una URL específica dentro del campus

        Args:
            url (str): URL a la que navegar
        """
        print(f"[INFO] Navegando a: {url}")
        self.driver.get(url)
        time.sleep(2)

    def descargar_pdf(self, url_pdf, nombre_archivo=None):
        """
        Descarga un PDF desde una URL

        Args:
            url_pdf (str): URL del PDF a descargar
            nombre_archivo (str): Nombre para guardar el archivo (opcional)
        """
        print(f"[INFO] Descargando PDF desde: {url_pdf}")
        self.driver.get(url_pdf)

        # Esperar a que se descargue
        time.sleep(3)

        print(f"[INFO] PDF descargado en: {self.download_path}")

    def esperar(self, segundos):
        """Espera una cantidad de segundos"""
        print(f"[INFO] Esperando {segundos} segundos...")
        time.sleep(segundos)

    def obtener_url_actual(self):
        """Retorna la URL actual"""
        return self.driver.current_url

    def hacer_screenshot(self, nombre="screenshot.png"):
        """Toma una captura de pantalla"""
        ruta = os.path.join(self.download_path, nombre)
        self.driver.save_screenshot(ruta)
        print(f"[INFO] Captura guardada en: {ruta}")
        return ruta

    def cerrar(self):
        """Cierra el navegador"""
        if self.driver:
            print("[INFO] Cerrando navegador...")
            self.driver.quit()


def main():
    """Función principal"""
    # Credenciales
    USUARIO = "235354"
    PASSWORD = "20403721833"

    # Crear instancia del scraper
    scraper = TechTituteScaper(USUARIO, PASSWORD)

    try:
        # Realizar login
        if scraper.login():
            print("\n" + "="*50)
            print("¡Login exitoso! Navegador listo para usar.")
            print(f"URL actual: {scraper.obtener_url_actual()}")
            print("="*50 + "\n")

            # Aquí puedes agregar más acciones después del login
            # Por ejemplo:
            # scraper.navegar_a_url("URL_DE_TU_MATERIA")
            # scraper.descargar_pdf("URL_DEL_PDF")

            # Mantener el navegador abierto para inspección manual
            print("[INFO] El navegador permanecerá abierto.")
            print("[INFO] Presiona Ctrl+C para cerrar...")

            # Esperar indefinidamente o hasta que el usuario cierre
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\n[INFO] Cerrando...")
        else:
            print("[ERROR] No se pudo iniciar sesión.")
            scraper.hacer_screenshot("login_failed.png")

    finally:
        scraper.cerrar()


if __name__ == "__main__":
    main()
