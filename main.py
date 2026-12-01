
import json
from gestion_productos import gestion_productos, buscar as buscar_producto

nombres = [
    "leche",
    "arroz",
    "aceite",
    "galleta picara",
    "coca cola 1.5 litros",
    "inka kola 1.5 litros"
]

precios = [4.50, 3.80, 11.00, 1.00, 7.00, 7.00]
stocks = [15, 30, 10, 10, 10, 10]

ventas = []
total_ventas = 0.0


def guardar_datos():
    datos = {
        "nombres": nombres,
        "precios": precios,
        "stocks": stocks,
        "ventas": ventas,
        "total_ventas": total_ventas
    }

    with open("bodega.json", "w") as archivo:
        json.dump(datos, archivo, indent=4)

    print("Datos guardados correctamente.")


def cargar_datos():
    global total_ventas

    try:
        with open("bodega.json", "r") as archivo:
            datos = json.load(archivo)

            nombres.clear()
            nombres.extend(datos["nombres"])

            precios.clear()
            precios.extend(datos["precios"])

            stocks.clear()
            stocks.extend(datos["stocks"])

            ventas.clear()
            ventas.extend(datos["ventas"])

            total_ventas = datos["total_ventas"]

            print("Datos cargados desde 'bodega.json'.")

    except FileNotFoundError:
        print("No se encontró archivo guardado previamente. Usando datos iniciales.")


def buscar(nombre):
    return buscar_producto(nombres, nombre)


def vender():
    global total_ventas

    nombre = input("Nombre del producto a vender: ")
    i = buscar(nombre)

    if i == -1:
        print("Producto no encontrado.")
        return

    cantidad = int(input(f"Cantidad a vender (Stock actual: {stocks[i]}): "))

    if cantidad <= 0:
        print("La cantidad debe ser mayor a cero.")
        return

    if cantidad > stocks[i]:
        print(f"Stock insuficiente. Solo quedan {stocks[i]} unidades disponibles.")
        return

    total = cantidad * precios[i]
    pago = float(input(f"Total a pagar: S/ {total:.2f}. Monto con el que paga: "))

    if pago < total:
        print("El monto ingresado no alcanza para completar la venta.")
        return

    vuelto = pago - total
    stocks[i] -= cantidad
    total_ventas = total_ventas + total
    ventas.append([nombres[i], cantidad, total])

    print("\n¡Venta realizada con éxito!")
    print(f"Producto: {nombres[i]}")
    print(f"Unidades vendidas: {cantidad}")
    print(f"Total a pagar: S/ {total:.2f}")
    print(f"Vuelto: S/ {vuelto:.2f}")
    print(f"Stock restante: {stocks[i]}")

    if stocks[i] <= 10:
        print(f"Aviso: {nombres[i]} tiene stock bajo ({stocks[i]} unidades).")


def ver_ventas():
    print("\n<<< HISTORIAL DE VENTAS >>>")

    if len(ventas) == 0:
        print("No hay ventas registradas.")
        return

    for v in ventas:
        print(f"Producto: {v[0]:<20} | Cantidad: {v[1]:<5} | Total: S/ {v[2]:.2f}")


def calcular_estadisticas():
    print("\n<<< RESUMEN ESTADÍSTICO DE CAJA >>>")

    if len(ventas) == 0:
        print("No hay datos para calcular estadísticas.")
        return

    num_ventas = len(ventas)
    promedio = total_ventas / num_ventas

    print(f"Número total de clientes atendidos: {num_ventas}")
    print(f"Monto total cobrado en caja: S/ {total_ventas:.2f}")
    print(f"Gasto promedio por cliente: S/ {promedio:.2f}")


def buscar_venta_producto():
    print("\n<<< BÚSQUEDA DE VENTAS POR PRODUCTO >>>")

    if len(ventas) == 0:
        print("No hay ventas registradas.")
        return

    busqueda = input("Ingrese el producto a consultar: ").strip().lower()
    encontrado = False

    for v in ventas:
        if v[0].lower() == busqueda:
            print(f"-> Venta encontrada | Cantidad: {v[1]} | Total: S/ {v[2]:.2f}")
            encontrado = True

    if not encontrado:
        print(f"No se registraron ventas del producto '{busqueda}'.")


def venta_mas_alta():  
    print("\n<<< VENTA DE MAYOR VALOR >>>")

    if len(ventas) == 0:
        print("No hay ventas registradas.")
        return

    mayor = ventas[0]

    for v in ventas:
        if v[2] > mayor[2]:
            mayor = v

    print("La transacción con el monto más alto fue:")
    print(f"-> Producto: {mayor[0]}")
    print(f"-> Cantidad: {mayor[1]} unidades")
    print(f"-> Monto: S/ {mayor[2]:.2f}")


def reporte_ventas():
    while True:
        print("\n<<< MÓDULO DE REPORTES Y ANÁLISIS >>>")
        print("1. Ver historial completo de ventas")
        print("2. Ver estadísticas y ticket promedio")
        print("3. Buscar ventas por producto")
        print("4. Ver la venta con el monto más alto")
        print("0. Volver al menú principal")

        opcion = input("Elija una opción: ").strip()

        if opcion == "1":
            ver_ventas()
        elif opcion == "2":
            calcular_estadisticas()
        elif opcion == "3":
            buscar_venta_producto()
        elif opcion == "4":
            venta_mas_alta()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente de nuevo.")


def main():
    cargar_datos()

    while True:
        print("\n<<< SISTEMA DE BODEGA >>>")
        print("1. Gestión de productos")
        print("2. Vender producto")
        print("3. Registro de ventas")
        print("4. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            gestion_productos(nombres, precios, stocks)

        elif opcion == "2":
            vender()

        elif opcion == "3":
            reporte_ventas()

        elif opcion == "4":
            guardar_datos()
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
