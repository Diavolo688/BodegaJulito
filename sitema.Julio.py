import json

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
        print("No se encontró archivo guardado previa. Usando datos iniciales.")


def buscar(nombre):
    for i in range(len(nombres)):
        if nombres[i].lower() == nombre.lower():
            return i
    return -1


def consultar():
    print("\n--- PRODUCTOS ---")
    valor_total = 0.0
    for i in range(len(nombres)):
        subtotal = precios[i] * stocks[i]
        valor_total = valor_total + subtotal
        print("Producto:", nombres[i],
              "| Precio: S/", precios[i],
              "| Stock:", stocks[i],
              "| Subtotal: S/", round(subtotal, 2))
    print("Total de productos registrados:", len(nombres))
    print("Valor total del inventario: S/", round(valor_total, 2))


def agregar():
    if len(nombres) >= 6:
        print("No se pueden agregar mas de 6 productos.")
        return

    nombre = input("Nombre del producto: ")

    if buscar(nombre) != -1:
        print("Ese producto ya existe.")
        return

    precio = float(input("Precio: "))
    stock = int(input("Stock inicial (minimo 10): "))

    if precio <= 0:
        print("El precio debe ser mayor que cero.")
        return

    if stock < 10:
        print("El stock inicial debe ser minimo 10.")
        return

    nombres.append(nombre)
    precios.append(precio)
    stocks.append(stock)

    print("Producto agregado correctamente.")


def actualizar():
    nombre = input("Nombre del producto a actualizar: ")
    i = buscar(nombre)

    if i == -1:
        print("Producto no encontrado.")
        return

    print("1. Actualizar precio")
    print("2. Actualizar stock")
    print("3. Reponer stock (sumar unidades)")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        nuevo_precio = float(input("Nuevo precio: "))

        if nuevo_precio > 0:
            precios[i] = nuevo_precio
            print("Precio actualizado.")
        else:
            print("El precio debe ser mayor que cero.")

    elif opcion == "2":
        nuevo_stock = int(input("Nuevo stock (minimo 10): "))

        if nuevo_stock >= 10:
            stocks[i] = nuevo_stock
            print("Stock actualizado.")
        else:
            print("El stock debe ser minimo 10.")

    elif opcion == "3":
        unidades = int(input("Unidades a agregar al stock: "))

        if unidades > 0:
            stocks[i] = stocks[i] + unidades
            print(f"Stock repuesto. Nuevo stock de {nombres[i]}: {stocks[i]}")
        else:
            print("La cantidad a agregar debe ser mayor que cero.")

    else:
        print("Opcion invalida.")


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

    print(f"\n¡Venta realizada con éxito!")
    print(f"Producto: {nombres[i]}")
    print(f"Unidades vendidas: {cantidad}")
    print(f"Total a pagar: S/ {total:.2f}")
    print(f"Vuelto: S/ {vuelto:.2f}")
    print(f"Stock restante: {stocks[i]}")

    if stocks[i] <= 10:
        print(f"Aviso: {nombres[i]} tiene stock bajo ({stocks[i]} unidades).")


def eliminar():
    nombre = input("Nombre del producto a eliminar: ")
    i = buscar(nombre)

    if i == -1:
        print("Producto no encontrado.")
        return

    print("Producto encontrado:", nombres[i], "| Precio: S/", precios[i], "| Stock:", stocks[i])
    confirmacion = input("¿Seguro que deseas eliminar este producto? (s/n): ").lower()
    if confirmacion != "s":
        print("Eliminación cancelada.")
        return

    nombres.pop(i)
    precios.pop(i)
    stocks.pop(i)

    print("Producto eliminado correctamente.")


def ver_ventas():
    print("\n--- HISTORIAL DE VENTAS ---")
    if len(ventas) == 0:
        print("No hay ventas registradas.")
        return

    for v in ventas:
        print(f"Producto: {v[0]:<20} | Cantidad: {v[1]:<5} | Total: S/ {v[2]:.2f}")


def calcular_estadisticas():
    print("\n--- RESUMEN ESTADÍSTICO DE CAJA ---")
    if len(ventas) == 0:
        print("No hay datos para calcular estadísticas.")
        return

    num_ventas = len(ventas)
    promedio = total_ventas / num_ventas

    print(f"Número total de clientes atendidos: {num_ventas}")
    print(f"Monto total cobrado en caja      : S/ {total_ventas:.2f}")
    print(f"Gasto promedio por cliente       : S/ {promedio:.2f}")


def buscar_venta_producto():
    print("\n--- BÚSQUEDA DE VENTAS POR PRODUCTO ---")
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
    print("\n--- VENTA DE MAYOR VALOR ---")
    if len(ventas) == 0:
        print("No hay ventas registradas.")
        return

    mayor = ventas[0]

    for v in ventas:
        if v[2] > mayor[2]:
            mayor = v

    print("La transacción con el monto más alto fue:")
    print(f"-> Producto : {mayor[0]}")
    print(f"-> Cantidad : {mayor[1]} unidades")
    print(f"-> Monto    : S/ {mayor[2]:.2f}")


def reporte_ventas():
    while True:
        print("\n=== MÓDULO DE REPORTES Y ANÁLISIS ===")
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
        print("\n===== SISTEMA DE BODEGA =====")
        print("1. Consultar productos")
        print("2. Agregar producto")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Vender producto")
        print("6. Registro de ventas")
        print("7. Salir")

        opcion = input("Elige una opcion: ")

        if opcion == "1":
            consultar()
        elif opcion == "2":
            agregar()
        elif opcion == "3":
            actualizar()
        elif opcion == "4":
            eliminar()
        elif opcion == "5":
            vender()
        elif opcion == "6":
            reporte_ventas()
        elif opcion == "7":
            guardar_datos()
            print("Programa finalizado.")
            break
        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    main()