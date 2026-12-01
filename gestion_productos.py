
def buscar(nombres, nombre):
    for i in range(len(nombres)):
        if nombres[i].lower() == nombre.strip().lower():
            return i
    return -1


def consultar(nombres, precios, stocks):
    print("\n<<< LISTA DE PRODUCTOS >>>")

    if len(nombres) == 0:
        print("No hay productos registrados.")
        return

    valor_total = 0

    for i in range(len(nombres)):
        subtotal = precios[i] * stocks[i]
        valor_total += subtotal

        print(f"{i + 1}. {nombres[i]} | Precio: S/ {precios[i]:.2f} | Stock: {stocks[i]}")

    print("\nTotal de productos:", len(nombres))
    print(f"Valor del inventario: S/ {valor_total:.2f}")


def agregar(nombres, precios, stocks):
    print("\n<<< AGREGAR PRODUCTO >>>")

    nombre = input("Nombre del producto: ").strip()

    if nombre == "":
        print("El nombre no puede estar vacio.")
        return

    if buscar(nombres, nombre) != -1:
        print("Ese producto ya existe.")
        return

    try:
        precio = float(input("Precio: S/ "))
        stock = int(input("Stock inicial: "))

        if precio <= 0 or stock < 10:
            print("El precio debe ser mayor a cero y el stock minimo es 10.")
            return

        nombres.append(nombre.lower())
        precios.append(round(precio, 2))
        stocks.append(stock)

        print("Producto agregado correctamente.")

    except ValueError:
        print("Ingrese valores numericos validos.")


def actualizar(nombres, precios, stocks):
    print("\n<<< ACTUALIZAR PRODUCTO >>>")

    consultar(nombres, precios, stocks)

    if len(nombres) == 0:
        return

    try:
        numero = int(input("\nSeleccione el numero del producto: "))

        if numero < 1 or numero > len(nombres):
            print("Producto no valido.")
            return

        i = numero - 1

        print("1. Actualizar precio")
        print("2. Actualizar stock")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            precio = float(input("Nuevo precio: S/ "))

            if precio > 0:
                precios[i] = round(precio, 2)
                print("Precio actualizado correctamente.")
            else:
                print("El precio debe ser mayor a cero.")

        elif opcion == "2":
            stock = int(input("Nuevo stock: "))

            if stock >= 10:
                stocks[i] = stock
                print("Stock actualizado correctamente.")
            else:
                print("El stock minimo es 10.")

        else:
            print("Opcion invalida.")

    except ValueError:
        print("Ingrese un numero valido.")


def eliminar(nombres, precios, stocks):
    print("\n<<< ELIMINAR PRODUCTO >>>")

    consultar(nombres, precios, stocks)

    if len(nombres) == 0:
        return

    try:
        numero = int(input("\nSeleccione el numero del producto: "))

        if numero < 1 or numero > len(nombres):
            print("Producto no valido.")
            return

        i = numero - 1

        confirmacion = input(
            f"¿Desea eliminar {nombres[i]}? (s/n): "
        ).lower()

        if confirmacion == "s":
            nombres.pop(i)
            precios.pop(i)
            stocks.pop(i)
            print("Producto eliminado correctamente.")
        else:
            print("Eliminacion cancelada.")

    except ValueError:
        print("Ingrese un numero valido.")


def buscar_producto(nombres, precios, stocks):
    print("\n<<< BUSCAR PRODUCTO >>>")

    termino = input("Ingrese el nombre o parte del nombre: ").strip().lower()

    if termino == "":
        print("Ingrese un nombre para buscar.")
        return

    encontrado = False

    for i in range(len(nombres)):
        if termino in nombres[i].lower():
            print(f"{nombres[i]} | Precio: S/ {precios[i]:.2f} | Stock: {stocks[i]}")
            encontrado = True

    if not encontrado:
        print("No se encontraron productos.")


def gestion_productos(nombres, precios, stocks):
    while True:
        print("\n<<< GESTION DE PRODUCTOS >>>")
        print("1. Consultar productos")
        print("2. Agregar producto")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            consultar(nombres, precios, stocks)

        elif opcion == "2":
            agregar(nombres, precios, stocks)

        elif opcion == "3":
            actualizar(nombres, precios, stocks)

        elif opcion == "4":
            eliminar(nombres, precios, stocks)

        elif opcion == "5":
            buscar_producto(nombres, precios, stocks)

        elif opcion == "0":
            break

        else:
            print("Opcion invalida.")
