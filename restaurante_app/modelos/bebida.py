from modelos.producto import Producto


class Bebida(Producto):
    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tamaño: str,
        tipo_envase: str
    ) -> None:
        super().__init__(codigo, nombre, categoria, precio)
        self.tamaño = tamaño
        self.tipo_envase = tipo_envase

    def mostrar_informacion(self) -> str:
        return (
            f"{super().mostrar_informacion()} | "
            f"Tamaño: {self.tamaño} | "
            f"Envase: {self.tipo_envase}"
        )