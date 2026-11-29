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
    for i in range(len(nombres)):
        print("Producto:", nombres[i],
              "| Precio: S/", precios[i],
              "| Stock:", stocks[i])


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

    stocks[i] -= cantidad
    total = cantidad * precios[i]

    total_ventas = total_ventas + total
    ventas.append([nombres[i], cantidad, total])

    print(f"\n¡Venta realizada con éxito!")
    print(f"Producto: {nombres[i]}")
    print(f"Unidades vendidas: {cantidad}")
    print(f"Total a pagar: S/ {total:.2f}")
    print(f"Stock restante: {stocks[i]}")


def eliminar():
    nombre = input("Nombre del producto a eliminar: ")
    i = buscar(nombre)

    if i == -1:
        print("Producto no encontrado.")
        return

    nombres.pop(i)
    precios.pop(i)
    stocks.pop(i)

    print("Producto eliminado correctamente.")


def reporte_ventas():
    print("\n--- REGISTRO DE VENTAS ---")

    if len(ventas) == 0:
        print("Todavia no hay ventas registradas.")
        return

    for venta in ventas:
        print("Producto:", venta[0],
              "| Cantidad:", venta[1],
              "| Total: S/", round(venta[2], 2))

    print("--------------------------------")
    print("Total de ventas: S/", round(total_ventas, 2))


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