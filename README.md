# Sistema de Restaurante

## Datos del estudiante

Nombre: Nahomy Masherli Guanipatin Caluña

## Descripción

Este proyecto es un sistema básico de restaurante desarrollado en Python mediante Programación Orientada a Objetos.

El programa permite:

- Registrar productos.
- Registrar bebidas.
- Registrar clientes.
- Listar productos y bebidas.
- Listar clientes.
- Evitar códigos de productos repetidos.
- Evitar identificaciones de clientes repetidas.

El sistema funciona mediante un menú interactivo en la consola.

## Estructura del proyecto

```text
proyecto_restaurante/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   ├── bebida.py
│   │   └── cliente.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
Responsabilidad de cada clase
Producto

La clase Producto representa los productos generales del restaurante.

Sus atributos son:

Código.
Nombre.
Categoría.
Precio.

También contiene el método mostrar_informacion().

Bebida

La clase Bebida hereda de la clase Producto.

Además de los datos de un producto, contiene:

Tamaño.
Tipo de envase.

La clase sobrescribe el método mostrar_informacion() para mostrar también sus datos específicos.

Cliente

La clase Cliente representa la información de los clientes registrados.

Sus atributos son:

Identificación.
Nombre.
Correo.
Restaurante

La clase Restaurante administra los productos y clientes.

Sus funciones principales son:

Registrar productos.
Registrar bebidas en la misma lista de productos.
Registrar clientes.
Validar códigos repetidos.
Validar identificaciones repetidas.
Listar productos.
Listar clientes.
main.py

El archivo main.py contiene el menú interactivo.

Desde este archivo se solicitan los datos mediante input() y se crean los objetos.

Relación entre Producto y Bebida

La clase Bebida hereda de la clase Producto porque una bebida es un tipo de producto.

Una bebida puede almacenarse en la misma lista que los productos y utilizar el método mostrar_informacion().

Principios SOLID aplicados
SRP — Principio de responsabilidad única

Cada clase tiene una responsabilidad específica:

Producto representa productos.
Bebida representa bebidas.
Cliente representa clientes.
Restaurante administra las colecciones.
main.py controla la interacción con el usuario.
OCP — Principio abierto/cerrado

La clase Bebida amplía el funcionamiento del sistema mediante herencia sin modificar la clase Producto.

LSP — Principio de sustitución de Liskov

Los objetos de la clase Bebida pueden utilizarse como objetos de tipo Producto.

Productos y bebidas se almacenan en una misma lista y utilizan el método mostrar_informacion() mediante polimorfismo.

Ejecución del programa

Para ejecutar el proyecto, abrir una terminal en la carpeta principal y escribir:

python restaurante_app/main.py

En algunos equipos también puede utilizarse:

python3 restaurante_app/main.py
Reflexión

La organización modular permite que cada clase tenga una responsabilidad clara.

Aplicar principios SOLID ayuda a crear programas más organizados, fáciles de mantener y más sencillos de ampliar en el futuro.


Después guarda con:

```text
Ctrl + S

Este README incluye lo solicitado: descripción, estructura, responsabilidades, relación entre Producto y Bebida, principios SRP, OCP y LSP, ejecución y reflexión.