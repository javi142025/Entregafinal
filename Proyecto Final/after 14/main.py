import funciones

def menu():
    funciones.crear_tabla(funciones.conectar_db())

    while True:
        print("\nMenu de Gestión de Productos:")
        print("1. Crear producto")
        print("2. Ver productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input('Selecciona una opcion: ')

        if opcion == '1':
            nombre = input('Nombre del producto: ')
            descripcion = input('Nombre del producto: ')
            cantidad = int(input('Nombre del producto: '))
            precio = float(input('Nombre del producto: '))
            categoria = input('Nombre del producto: ')
            funciones.crear_producto(funciones.conectar_db(),nombre,descripcion,cantidad,precio,categoria)
        elif opcion == '2':
            productos = funciones.leer_productos(funciones.conectar_db())
            if productos:
                for producto in productos:
                    print(producto)
        elif opcion == '5':
            print("Saliendo...")
            break
        else:
            print("Opcion invalida!")


menu()
