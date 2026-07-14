from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def registrar_producto(restaurante: Restaurante) -> None:
    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input("Código: ")
    nombre = input("Nombre: ")
    categoria = input("Categoría: ")

    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("El precio debe ser un número.")
        return

    producto = Producto(codigo, nombre, categoria, precio)

    if restaurante.registrar_producto(producto):
        print("Producto registrado correctamente.")
    else:
        print("Ya existe un producto con ese código.")


def registrar_bebida(restaurante: Restaurante) -> None:
    print("\n--- REGISTRAR BEBIDA ---")

    codigo = input("Código: ")
    nombre = input("Nombre: ")
    categoria = input("Categoría: ")

    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("El precio debe ser un número.")
        return

    tamaño = input("Tamaño: ")
    tipo_envase = input("Tipo de envase: ")

    bebida = Bebida(
        codigo,
        nombre,
        categoria,
        precio,
        tamaño,
        tipo_envase
    )

    if restaurante.registrar_producto(bebida):
        print("Bebida registrada correctamente.")
    else:
        print("Ya existe un producto con ese código.")


def registrar_cliente(restaurante: Restaurante) -> None:
    print("\n--- REGISTRAR CLIENTE ---")

    identificacion = input("Identificación: ")
    nombre = input("Nombre: ")
    correo = input("Correo: ")

    cliente = Cliente(
        identificacion,
        nombre,
        correo
    )

    if restaurante.registrar_cliente(cliente):
        print("Cliente registrado correctamente.")
    else:
        print("Ya existe un cliente con esa identificación.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- LISTA DE PRODUCTOS ---")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for producto in productos:
        print(producto)


def listar_clientes(restaurante: Restaurante) -> None:
    print("\n--- LISTA DE CLIENTES ---")

    clientes = restaurante.listar_clientes()

    if not clientes:
        print("No existen clientes registrados.")
        return

    for cliente in clientes:
        print(cliente)


def main() -> None:
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto(restaurante)

        elif opcion == "2":
            registrar_bebida(restaurante)

        elif opcion == "3":
            registrar_cliente(restaurante)

        elif opcion == "4":
            listar_productos(restaurante)

        elif opcion == "5":
            listar_clientes(restaurante)

        elif opcion == "6":
            print("Programa finalizado.")
            break

        else:
            print("Opción incorrecta. Intente nuevamente.")


if __name__ == "__main__":
    main()