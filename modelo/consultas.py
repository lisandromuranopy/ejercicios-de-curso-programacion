from .conexion import ConexionDB

def crear_tablas():
    conn = ConexionDB()
    
    sql_categoria_create = '''CREATE TABLE IF NOT EXISTS Categorias(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Nombre VARCHAR(50) UNIQUE)'''
    
    
    sql_marca_create = '''CREATE TABLE IF NOT EXISTS Marcas(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Nombre VARCHAR(50) UNIQUE)'''
        

    sql_prod_create = '''CREATE TABLE IF NOT EXISTS Productos(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Nombre VARCHAR(100),
        Precio REAL,
        TieneRGB INTEGER,
        ID_Categoria INTEGER,
        ID_Marca INTEGER,
        FOREIGN KEY(ID_Categoria) REFERENCES Categorias(ID),
        FOREIGN KEY(ID_Marca) REFERENCES Marcas(ID))'''

   
    sql_categoria_seed = "INSERT OR IGNORE INTO Categorias(Nombre) VALUES ('Procesador'), ('Ram'), ('GPU'), ('Teclado')"
    sql_marca_seed = "INSERT OR IGNORE INTO Marcas(Nombre) VALUES ('Intel'), ('AMD'), ('Nvidia'), ('Corsair')"

    try:
       
        conn.cursor.execute(sql_categoria_create)
        conn.cursor.execute(sql_marca_create)
        conn.cursor.execute(sql_prod_create)
        
        
        conn.cursor.execute(sql_categoria_seed)
        conn.cursor.execute(sql_marca_seed)
        
        conn.cerrar()
    except Exception as e:
        print(f"Error creando base de datos: {e}")

class Producto:
    def __init__(self, nombre, precio, rgb, categoria_id, marca_id):
        self.nombre = nombre
        self.precio = precio
        self.rgb = rgb
        self.categoria_id = categoria_id
        self.marca_id = marca_id

def listar_datos(tabla):
    conn = ConexionDB()
    sql = f"SELECT * FROM {tabla}"
    conn.cursor.execute(sql)
    datos = conn.cursor.fetchall()
    conn.cerrar()
    return datos

def guardar(producto):
    conn = ConexionDB()
    sql = f"""INSERT INTO Productos (Nombre, Precio, TieneRGB, ID_Categoria, ID_Marca) 
              VALUES ('{producto.nombre}', '{producto.precio}', {producto.rgb}, {producto.categoria_id}, {producto.marca_id})"""
    conn.cursor.execute(sql)
    conn.cerrar()

def listar_productos():
    conn = ConexionDB()
    # Unimos las 3 tablas para ver los nombres reales
    sql = """SELECT p.ID, p.Nombre, p.Precio, p.TieneRGB, c.Nombre, m.Nombre 
             FROM Productos as p
             INNER JOIN Categorias as c ON p.ID_Categoria = c.ID
             INNER JOIN Marcas as m ON p.ID_Marca = m.ID
             ORDER BY p.ID DESC"""
    conn.cursor.execute(sql)
    datos = conn.cursor.fetchall()
    conn.cerrar()
    return datos

def eliminar(id_prod):
    conn = ConexionDB()
    sql = f"DELETE FROM Productos WHERE ID = {id_prod}"
    conn.cursor.execute(sql)
    conn.cerrar()