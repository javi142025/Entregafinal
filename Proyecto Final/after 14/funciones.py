import sqlite3

# conectar a la base de datos
def conectar_db():
    conn = sqlite3.connect('productos.db')
    return conn

# crear tabla
def crear_tabla(conn):
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS productos (
                     id INTEGER PRIMARY KEY AUTOINCREMENT,
                     nombre TEXT NOT NULL,
                     descripcion TEXT,
                     cantidad INTEGER NOT NULL,
                     precio REAL NOT NULL,
                     categoria TEXT)''')
    conn.commit()

# crear producto nuevo
def crear_producto(conn,nombre,descripcion,cantidad,precio,categoria):
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO productos (nombre,descripcion,cantidad,precio,categoria) VALUES (?,?,?,?,?)''',(nombre,descripcion,cantidad,precio,categoria))
    conn.commit()
    print("producto creado exitosamente!")
    conn.close()

def leer_productos(conn):
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM productos') #ejecutamos consulta
    resultados = cursor.fetchall() #obtenemos resultados
    productos = []
    for fila in resultados:
        producto = {
            'id': fila[0],
            'nombre': fila[1],
            'descripcion': fila[2],
            'cantidad': fila[3],
            'precio': fila[4],
            'categoria': fila[5]
        }
        productos.append(producto)    
    return productos