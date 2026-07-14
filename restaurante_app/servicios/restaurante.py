from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    def __init__(self) -> None:
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        for producto_registrado in self.productos:
            if producto_registrado.codigo == producto.codigo:
                return False

        self.productos.append(producto)
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        for cliente_registrado in self.clientes:
            if cliente_registrado.identificacion == cliente.identificacion:
                return False

        self.clientes.append(cliente)
        return True

    def listar_productos(self) -> list[str]:
        return [
            producto.mostrar_informacion()
            for producto in self.productos
        ]

    def listar_clientes(self) -> list[str]:
        return [
            cliente.mostrar_informacion()
            for cliente in self.clientes
        ]