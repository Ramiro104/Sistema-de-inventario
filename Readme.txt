🖥️ Sistema de Inventario TI

Aplicación de escritorio desarrollada en Python para la gestión de equipos tecnológicos, con base de datos SQLite, exportación a Excel y distribución mediante ejecutable (.exe) para Windows.

Proyecto creado como parte de mi portafolio profesional en informática.

✨ Características

Registro de equipos TI

Edición y eliminación de registros

Búsqueda por nombre, marca, serie, ubicación o estado

Base de datos local con SQLite

Exportación del inventario a archivo Excel

Ejecutable independiente para Windows

Instalador con acceso directo y desinstalador

🛠️ Tecnologías utilizadas

Python 3

SQLite3

OpenPyXL

PyInstaller

Inno Setup

📂 Estructura del proyecto
SistemaInventario/
│
├── main.py
├── database.py
├── listas-de-control.ico
├── README.md
└── dist/
    └── SistemaInventario.exe

▶️ Cómo ejecutar el proyecto
Opción 1 — Ejecutar el programa directamente

Descargar la carpeta del proyecto

Ir a:

dist/


Ejecutar:

SistemaInventario.exe


No requiere instalación de Python.

Opción 2 — Ejecutar desde código fuente

Instalar dependencias:

pip install openpyxl


Ejecutar:

python main.py

🗄️ Ubicación de la base de datos

La base de datos se guarda automáticamente en:

C:\Users\TU_USUARIO\AppData\Local\SistemaInventario\


Esto sigue el estándar profesional de aplicaciones Windows.

📊 Exportación a Excel

El sistema permite exportar el inventario a:

Escritorio\inventario_ti.xlsx

👨‍💻 Autor

Ramiro Andrés Saldivia Hermosilla
Área: Informática / Soporte TI / Desarrollo básico en Python

Proyecto desarrollado con fines de aprendizaje, práctica y portafolio profesional.

📄 Licencia

Uso libre para fines educativos y de demostración.