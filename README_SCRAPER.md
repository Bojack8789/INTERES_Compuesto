# TECH Universidad - Web Scraper de PDFs

Este programa automatiza el inicio de sesión en el campus virtual de TECH Universidad y permite descargar PDFs de tu carrera de forma automatizada.

## 📋 Requisitos Previos

1. **Python 3.7 o superior**
   ```bash
   python3 --version
   ```

2. **Google Chrome instalado**
   - El script usa ChromeDriver para automatizar Chrome

3. **ChromeDriver**
   - Opción 1: Instalar manualmente desde https://chromedriver.chromium.org/
   - Opción 2: Usar webdriver-manager (incluido en requirements.txt) que lo descarga automáticamente

## 🚀 Instalación

1. **Clonar o descargar este repositorio**

2. **Instalar las dependencias de Python**
   ```bash
   pip install -r requirements.txt
   ```

   O si usas pip3:
   ```bash
   pip3 install -r requirements.txt
   ```

## 💻 Uso

### Ejecución Básica

Para ejecutar el script con las credenciales ya configuradas:

```bash
python3 techtitute_scraper.py
```

El script:
1. Abrirá una ventana de Chrome
2. Navegará automáticamente a la página de login
3. Ingresará tus credenciales
4. Iniciará sesión
5. Te mostrará la URL donde te encuentras
6. Mantendrá el navegador abierto para que puedas navegar manualmente o dar más instrucciones

### Personalización

#### Cambiar credenciales

Edita el archivo `techtitute_scraper.py` y modifica estas líneas:

```python
USUARIO = "235354"
PASSWORD = "20403721833"
```

#### Usar desde código Python

```python
from techtitute_scraper import TechTituteScaper

# Crear instancia
scraper = TechTituteScaper(
    usuario="235354",
    password="20403721833",
    download_path="./mis_pdfs"  # Opcional: ruta personalizada
)

# Hacer login
if scraper.login():
    # Navegar a una URL específica
    scraper.navegar_a_url("https://url-de-tu-materia")

    # Descargar un PDF
    scraper.descargar_pdf("https://url-del-pdf.pdf")

    # Esperar un tiempo
    scraper.esperar(3)

    # Tomar screenshot
    scraper.hacer_screenshot("mi_captura.png")

# Cerrar cuando termines
scraper.cerrar()
```

## 📁 Estructura del Proyecto

```
.
├── techtitute_scraper.py    # Script principal
├── requirements.txt         # Dependencias de Python
├── README_SCRAPER.md       # Este archivo
└── descargas_tech/         # Carpeta donde se guardan los PDFs (se crea automáticamente)
```

## 🔧 Funcionalidades

### Clase `TechTituteScaper`

- `__init__(usuario, password, download_path)` - Inicializa el scraper
- `login()` - Realiza el inicio de sesión
- `navegar_a_url(url)` - Navega a una URL específica
- `descargar_pdf(url_pdf, nombre_archivo)` - Descarga un PDF
- `esperar(segundos)` - Espera un tiempo determinado
- `obtener_url_actual()` - Obtiene la URL actual
- `hacer_screenshot(nombre)` - Toma una captura de pantalla
- `cerrar()` - Cierra el navegador

## 🐛 Solución de Problemas

### Error: "chromedriver not found"
Instala ChromeDriver:
```bash
pip install webdriver-manager
```

### Error: "Chrome binary not found"
Asegúrate de tener Google Chrome instalado en tu sistema.

### El login no funciona
1. Verifica que las credenciales sean correctas
2. Revisa la captura de pantalla `login_error.png` que se genera automáticamente
3. Es posible que la estructura HTML del sitio haya cambiado y necesites ajustar los selectores

### Los PDFs no se descargan
1. Verifica los permisos de la carpeta `descargas_tech`
2. Asegúrate de que la URL del PDF sea correcta
3. Algunos PDFs pueden requerir estar logueado para descargarlos

## 📝 Notas

- Los PDFs se descargan automáticamente en la carpeta `descargas_tech/`
- El navegador se mantiene abierto por defecto para que puedas inspeccionar visualmente
- Para modo headless (sin interfaz gráfica), descomenta la línea en el código:
  ```python
  chrome_options.add_argument("--headless")
  ```

## 🔐 Seguridad

- **IMPORTANTE**: No compartas este código con tus credenciales incluidas
- Las credenciales están en texto plano en el código (considera usar variables de entorno para producción)
- Este script es para uso personal y educativo

## 📧 Siguiente Paso

Una vez que el script funcione correctamente y puedas iniciar sesión, me puedes dar las siguientes instrucciones para:
- Navegar a secciones específicas
- Localizar y descargar PDFs específicos
- Automatizar la descarga masiva de materiales

## ⚖️ Disclaimer

Este script es para uso personal y educativo. Asegúrate de cumplir con los términos de servicio de TECH Universidad al usar este programa.
