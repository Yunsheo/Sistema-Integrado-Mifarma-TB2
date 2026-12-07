# SISTEMA DE REGISTRO DE VENTAS "MI FARMA"
# RESPONSABLE : FRANZ CACERES MIRANDA
def moduloventas():
    total_turno = 0
    numero_boleta = 0

    continuar_turno = "si"

    while continuar_turno == "si":

        numero_boleta += 1
        subtotal = 0

        print("\n=== BOLETA N°", numero_boleta, "===")

        continuar_producto = "si"

        while continuar_producto == "si":

            producto = input("\nIngrese el nombre del producto: ")
            precio = float(input("Ingrese el precio unitario: S/ "))
            cantidad = int(input("Ingrese la cantidad: "))

            importe = precio * cantidad

            subtotal += importe

            print("Subtotal del producto: S/", round(importe, 2))

            continuar_producto = input(
                "\n¿Desea registrar otro producto? (si/no): "
            ).lower()

        # Aplicar descuento
        monedero = input(
            "\n¿El cliente utiliza Monedero del Ahorro? (si/no): "
        ).lower()

        descuento = 0

        if monedero == "si":
            descuento = subtotal * 0.10

        total_pagar = subtotal - descuento

        # Acumular las ventas del turno
        total_turno += total_pagar

        # Mostrar boleta
        print("\n========== RESUMEN DE BOLETA ==========")
        print("Número de boleta:", numero_boleta)
        print("Subtotal: S/", round(subtotal, 2))
        print("Descuento: S/", round(descuento, 2))
        print("Total a pagar: S/", round(total_pagar, 2))
        print("=======================================")
        continuar_turno = input(
            "\n¿Desea registrar otra boleta? (si/no): "
        ).lower()

    # Resumen final del turno
    print("\n========== CIERRE DE TURNO ==========")
    print("Boletas registradas:", numero_boleta)
    print("Total vendido en el turno: S/", round(total_turno, 2))
    print("=====================================")
