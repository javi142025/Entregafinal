# ------------------------------------------------------- #
# que es pip ?
# Pip es el administrador de paquetes oficial de Python. Su nombre proviene del acrónimo "Pip Installs Packages". Es una herramienta que facilita la instalación, desinstalación y gestión de bibliotecas y paquetes de Python desde el repositorio oficial de Python, conocido como PyPI (Python Package Index).

# ver instalación
# pip --version
# ------------------------------------------------------- #
from colorama import Fore, Style, init
init(autoreset=True)

# print(Fore.GREEN + f"| {'1. Agregar producto':<48} |")
# ------------------------------------------------------- #

# SECUENCIAS ANSI
#Las secuencias ANSI (del inglés ANSI escape sequences) son una serie de códigos especiales que permiten controlar cómo se muestra el texto en la terminal o consola de un sistema. Estas secuencias, definidas inicialmente por el estándar ANSI (American National Standards Institute), se utilizan para agregar colores, cambiar el formato del texto (por ejemplo, hacerlo negrita o subrayado) o controlar la posición del cursor en la pantalla.

# ESTRUCTURA DE UNA SECUENCIA ANSI
# Un código de formato lo forma el carácter Escape seguido por tres números enteros separados por un punto y coma (;):
# el primero de estos números (un valor de 0 a 7) establece el estilo del texto (negrita, subrayado, etc)
# el segundo número (de 30 a 37) fija el color del texto
# el último número (de 40 a 47) el color del fondo:

# \033[cod_formato;cod_color_texto;cod_color_fondom

# Cambiar color del texto a verde
print("\033[32mEste texto es verde\033[0m")

# Negrita y rojo
print("\033[1;31mTexto en negrita y rojo\033[0m")

# Fondo azul
print("\033[44mTexto con fondo azul\033[0m")
# --------------------------------------------------------- #
def imprimir_encabezado():
    """Imprime el encabezado de una tabla con formato ajustado y color."""
    print(Fore.LIGHTBLUE_EX + "+------+----------------------+----------------------+----------+-------------+-------------------+")
    print(Fore.LIGHTBLUE_EX + f"| {'ID':^4} | {'Nombre':^20} | {'Descripción':^20} | {'Cantidad':^8} | {'Precio':^11} | {'Categoría':^17} |")
    print(Fore.LIGHTBLUE_EX + "+------+----------------------+----------------------+----------+-------------+-------------------+")

def formatear_producto(producto):
    """
    Devuelve una cadena formateada con los datos de un producto centrados para una tabla.
    Usa texto blanco brillante para mejorar la visualización.
    """
    return Fore.WHITE + Style.BRIGHT + f"| {producto[0]:^4} | {producto[1][:20]:^20} | {producto[2][:20]:^20} | {producto[3]:^8} | ${producto[4]:^10.2f} | {producto[5][:17]:^17} |"

def imprimir_final():
    print(Fore.LIGHTBLUE_EX + "+------+----------------------+----------------------+----------+-------------+-------------------+" )


# Ejemplos de productos con diferentes niveles de stock
productos_prueba = [
    (1, 'Laptop', 'Computadora portátil', 30, 1500.50, 'Tecnología'),      
    (2, 'Smartphone', 'Teléfono inteligente', 15, 800.75, 'Electrónica'),  
    (3, 'Cable USB', 'Cable de carga', 5, 10.99, 'Accesorios')             
]

# Probar la función con los diferentes productos
def probar_formatear_producto():
    print("Probando función formatear_producto():\n")
    imprimir_encabezado()
    for producto in productos_prueba:
        print(formatear_producto(producto))
    imprimir_final()

# Ejecutar la prueba
probar_formatear_producto()

def mostrar_menu():
    """Muestra el menú principal con una mejora visual."""
    print(Fore.CYAN + "+" + "-" * 50 + "+")
    print(Fore.CYAN + f"|{' MENÚ PRINCIPAL ':^50}|")
    print(Fore.CYAN + "+" + "-" * 50 + "+")
    print(Fore.GREEN + f"| {'1. Agregar producto':<48} |")
    print(Fore.GREEN + f"| {'2. Mostrar productos':<48} |")
    print(Fore.GREEN + f"| {'3. Actualizar producto':<48} |")
    print(Fore.GREEN + f"| {'4. Eliminar producto':<48} |")
    print(Fore.GREEN + f"| {'5. Buscar producto':<48} |")
    print(Fore.GREEN + f"| {'6. Reporte de bajo stock':<48} |")
    print(Fore.GREEN + f"| {'7. Salir':<48} |")
    print(Fore.CYAN + "+" + "-" * 50 + "+")

print()
mostrar_menu()  
import time

def mostrar_espera():
    """Muestra puntos en la consola durante 2 segundos y luego limpia la pantalla."""
    tiempo_total = 2  # Tiempo total en segundos
    cantidad_puntos = 20  # Cantidad de puntos que se imprimirán

    intervalo = tiempo_total / cantidad_puntos  # Intervalo de tiempo entre cada punto
    input(Fore.YELLOW + '\npresione enter para continuar...')
    for _ in range(cantidad_puntos):
        print(Fore.YELLOW + '.', end='', flush=True)  # Imprime un punto sin salto de línea
        time.sleep(intervalo) # pausa la ejecución del programa durante el tiempo especificado en segundos
    
    print()  # Salto de línea al final

mostrar_espera()   


print("Cara feliz: \U0001F600")
print("Cara con lágrimas de risa: \U0001F602")
print("Cara pensando: \U0001F914")

def mostrar_estado_pedido():
    estados = [
        "\U0001F4E6 Pedido recibido",        # 📦
        "\U0001F468\u200D\U0001F373 Preparando tu comida",  # 👨‍🍳
        "\U0001F69A Pedido en camino",      # 🚚
        "\U0001F37D Pedido entregado"       # 🍽️
    ]
    
    for estado in estados:
        print(estado)
        time.sleep(2)  # Simula la espera de un proceso real

def mostrar_resumen_pedido():
    print("\nResumen del pedido:")
    print("\U0001F355 Pizza Margherita")   # 🍕
    print("\U0001F964 Bebida: Coca-Cola") # 🥤
    print("\U0001F370 Postre: Tarta de queso")  # 🍰
    print("\U0001F4B5 Total: $25.99")     # 💵
    print("\U000023F0 Tiempo estimado: 30 minutos")  # ⏰

def main():
    print("Bienvenido a FoodTrack \U0001F6F5\U0001F374")  # 🛵🍴
    print("Tu pedido está siendo procesado...\n")

    mostrar_estado_pedido()

    print("\n\U00002705 ¡Tu pedido ha sido entregado!")  # ✅
    mostrar_resumen_pedido()

main()

print('\U0001F1E6\U0001F1F7 VAMOS ARGENTINA!!! \U0001F1E6\U0001F1F7')  # 🇦🇷