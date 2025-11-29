import tkinter as tk
from tkinter import ttk, messagebox
from modelo import consultas

class Frame(tk.Frame):
    def __init__(self, root=None):
        super().__init__(root, width=600, height=500)
        self.root = root
        self.pack()
        self.config(bg="#f0f0f0")
        
        self.dict_categorias = {}
        self.dict_marcas = {}

        self.campos_producto()
        self.tabla_datos()
        self.llenar_combos()

    def llenar_combos(self):
        # Cargar Categorias de la DB al Combobox
        datos_cat = consultas.listar_datos("Categorias")
        nombres_cat = []
        for id_cat, nombre in datos_cat:
            self.dict_categorias[nombre] = id_cat
            nombres_cat.append(nombre)
        self.combo_categoria['values'] = nombres_cat

        # Cargar Marcas de la DB al Combobox
        datos_marca = consultas.listar_datos("Marcas")
        nombres_marca = []
        for id_marca, nombre in datos_marca:
            self.dict_marcas[nombre] = id_marca
            nombres_marca.append(nombre)
        self.combo_marca['values'] = nombres_marca

    def campos_producto(self):
        # 1. Input Nombre
        tk.Label(self, text="Nombre Componente:").grid(row=0, column=0, padx=10, pady=10)
        self.nombre = tk.StringVar()
        self.entry_nombre = tk.Entry(self, textvariable=self.nombre)
        self.entry_nombre.grid(row=0, column=1, padx=10, pady=10)

        # 2. Input Precio
        tk.Label(self, text="Precio ($):").grid(row=1, column=0, padx=10, pady=10)
        self.precio = tk.StringVar()
        self.entry_precio = tk.Entry(self, textvariable=self.precio)
        self.entry_precio.grid(row=1, column=1, padx=10, pady=10)

        # 3. Input Categoria (Combobox)
        tk.Label(self, text="Categoría:").grid(row=2, column=0, padx=10, pady=10)
        self.combo_categoria = ttk.Combobox(self, state="readonly")
        self.combo_categoria.grid(row=2, column=1, padx=10, pady=10)

        # 4. Input Marca (Combobox)
        tk.Label(self, text="Marca:").grid(row=3, column=0, padx=10, pady=10)
        self.combo_marca = ttk.Combobox(self, state="readonly")
        self.combo_marca.grid(row=3, column=1, padx=10, pady=10)

        # 5. Input RGB (Checkbox)
        tk.Label(self, text="Extras:").grid(row=4, column=0, padx=10, pady=10)
        self.valor_rgb = tk.IntVar()
        self.check_rgb = tk.Checkbutton(self, text="Tiene luces RGB", variable=self.valor_rgb)
        self.check_rgb.grid(row=4, column=1, padx=10, pady=10, sticky="w")

        # Botones
        self.btn_guardar = tk.Button(self, text="Guardar", command=self.guardar_datos, bg="green", fg="white")
        self.btn_guardar.grid(row=5, column=0, columnspan=2, sticky="we", padx=10, pady=10)
        
        self.btn_eliminar = tk.Button(self, text="Eliminar", command=self.eliminar_datos, bg="red", fg="white")
        self.btn_eliminar.grid(row=7, column=0, columnspan=2, sticky="we", padx=10, pady=10)

    def tabla_datos(self):
        self.tabla = ttk.Treeview(self, columns=('Nombre', 'Precio', 'RGB', 'Categoria', 'Marca'))
        self.tabla.grid(row=6, column=0, columnspan=2, padx=10)
        
        self.tabla.heading('#0', text='ID')
        self.tabla.heading('#1', text='Nombre')
        self.tabla.heading('#2', text='Precio')
        self.tabla.heading('#3', text='RGB')
        self.tabla.heading('#4', text='Categoría')
        self.tabla.heading('#5', text='Marca')
        
        # Achicamos la columna ID que es solo un numero
        self.tabla.column("#0", width=40)

        self.actualizar_tabla()

    def guardar_datos(self):
        if not self.combo_categoria.get() or not self.combo_marca.get():
            messagebox.showerror("Error", "Faltan datos")
            return

        id_cat = self.dict_categorias[self.combo_categoria.get()]
        id_marca = self.dict_marcas[self.combo_marca.get()]

        prod = consultas.Producto(
            self.nombre.get(), self.precio.get(), self.valor_rgb.get(), id_cat, id_marca
        )
        consultas.guardar(prod)
        self.actualizar_tabla()
        self.limpiar_campos()

    def eliminar_datos(self):
        try:
            id_prod = self.tabla.item(self.tabla.focus())['text']
            consultas.eliminar(id_prod)
            self.actualizar_tabla()
        except:
            messagebox.showerror("Error", "Selecciona un item para borrar")

    def actualizar_tabla(self):
        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)
        
        datos = consultas.listar_productos()
        for d in datos:
            txt_rgb = "Sí" if d[3] == 1 else "No"
            self.tabla.insert('', 0, text=d[0], values=(d[1], f"${d[2]}", txt_rgb, d[4], d[5]))

    def limpiar_campos(self):
        self.nombre.set("")
        self.precio.set("")
        self.combo_categoria.set("")
        self.combo_marca.set("")
        self.valor_rgb.set(0)