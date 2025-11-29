# 💻 T.P. Final - Sistema de Gestión de Stock de Hardware
## Alumno: lisandro murano
## Curso intermedio de python

# Descripción del Proyecto

Este proyecto implementa un sistema CRUD (Crear, Leer, Actualizar, Eliminar) para la gestión de inventario de componentes de PC (Hardware). La aplicación está construida bajo la arquitectura **Modelo-Vista-Controlador (MVC)**.

# Tecnologías Utilizadas

* **Lenguaje:** Python 3.x
* **Interfaz Gráfica (GUI):** Tkinter
* **Base de Datos:** SQLite3 (Base de datos embebida, el archivo `inventario.db` se genera automáticamente al primer inicio).

# Estructura del Proyecto

Esta es la organisación del código, fundamental para el patrón MVC:
gestion_harware/
├── modelo/             + Lógica del Modelo (Conexión a DB y consultas)
├── visual/             + Lógica de la Vista (Interfaz Gráfica Tkinter)
├── main.py             + Punto de entrada de la aplicación
├── inventario.db       #+ Archivo de Base de Datos (generado automáticamente)
├── requirements.txt    + Lista de dependencias
└── README.md           + Este documento

#  Instrucciones de Ejecución

1.  Asegúrese de tener una instalación estándar de **Python 3.8 o superior**.
2.  Navegue a la carpeta raíz del proyecto (`gestion_harware`) en la terminal.
3.  Ejecute la aplicación con el siguiente comando:
    ```bash
    python main.py
    ```