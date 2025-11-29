import tkinter as tk
from visual.ventana import Frame
from modelo.consultas import crear_tablas

print("PASO 1: Archivos importados correctamente.") # NUEVA LÍNEA

def main():
    print("PASO 2: La función main() ha sido llamada.") # NUEVA LÍNEA
    
    # 1. Crea la base de datos si no existe
    crear_tablas()
    print("PASO 3: Base de datos creada/verificada.") # NUEVA LÍNEA
    
    # 2. Configura la ventana
    root = tk.Tk()
    root.title("Gestor de Hardware - TP Final")
    root.resizable(False, False)
    
    # root.iconbitmap('img/tu_icono.ico')
    
    app = Frame(root=root)
    print("PASO 4: Ventana Tkinter inicializada. Esperando que aparezca la gráfica...") # NUEVA LÍNEA
    app.mainloop()

if __name__ == '__main__':
    main()
    