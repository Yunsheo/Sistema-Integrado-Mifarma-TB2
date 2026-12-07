# MÓDULO 3: GESTIÓN DE PERSONAL - BOTICAS MIFARMA


# Listas del personal (se conservan mientras el sistema está abierto)
codigos_personal = ["EMP-001", "EMP-002", "EMP-003"]
nombres_personal = ["ROSA QUISPE", "LUIS MENDOZA", "ANA TORRES"]
cargos_personal = ["Químico farmacéutico", "Técnico en farmacia", "Cajero"]
sueldos_personal = [3500.0, 1800.0, 1300.0]

# Cargos disponibles y tasa de descuento (valor referencial del ejercicio)
cargos_disponibles = ["Químico farmacéutico", "Técnico en farmacia", "Cajero", "Administrador"]
tasa_descuento = 0.13


def modulopersonal():
    opcion = ""

    while opcion != "5":
        print("\n==============================================")
        print("        MÓDULO DE GESTIÓN DE PERSONAL         ")
        print("==============================================")
        print("1. Registrar empleado")
        print("2. Listar empleados")
        print("3. Calcular planilla")
        print("4. Buscar empleado por código")
        print("5. Volver al menú principal")
        print("==============================================")

        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            # Registro de un nuevo empleado con validación de cada dato
            print("\n--- REGISTRO DE EMPLEADO ---")

            codigo = input("Código del empleado (ejemplo: EMP-004): ").strip().upper()
            while codigo == "" or codigo in codigos_personal:
                if codigo == "":
                    print("Error: el código no puede estar vacío.")
                else:
                    print("Error: el código ya está registrado.")
                codigo = input("Código del empleado (ejemplo: EMP-004): ").strip().upper()

            nombre = input("Nombre completo: ").strip().upper()
            while nombre == "":
                print("Error: el nombre no puede estar vacío.")
                nombre = input("Nombre completo: ").strip().upper()

            print("Cargos disponibles:")
            for i in range(len(cargos_disponibles)):
                print(str(i + 1) + ". " + cargos_disponibles[i])
            cargo_opcion = input("Seleccione el cargo (1-4): ").strip()
            while cargo_opcion not in ["1", "2", "3", "4"]:
                print("Error: cargo no válido. Ingrese un número del 1 al 4.")
                cargo_opcion = input("Seleccione el cargo (1-4): ").strip()

            sueldo_texto = input("Sueldo bruto mensual (S/): ").strip()
            while not (sueldo_texto.replace(".", "", 1).isdigit() and float(sueldo_texto) > 0):
                print("Error: el sueldo debe ser un número mayor que 0.")
                sueldo_texto = input("Sueldo bruto mensual (S/): ").strip()

            codigos_personal.append(codigo)
            nombres_personal.append(nombre)
            cargos_personal.append(cargos_disponibles[int(cargo_opcion) - 1])
            sueldos_personal.append(float(sueldo_texto))
            print("\nEmpleado " + codigo + " registrado correctamente.")

        elif opcion == "2":
            # Listado de todos los empleados registrados
            print("\n--- LISTA DE EMPLEADOS ---")
            if len(codigos_personal) == 0:
                print("No hay empleados registrados.")
            else:
                for i in range(len(codigos_personal)):
                    print(f"{i + 1}. {codigos_personal[i]} | {nombres_personal[i]} | "
                          f"{cargos_personal[i]} | S/ {sueldos_personal[i]:.2f}")
                print("Total de empleados: " + str(len(codigos_personal)))

        elif opcion == "3":
            # Cálculo de la planilla: descuento y sueldo neto por empleado
            print("\n--- PLANILLA MENSUAL ---")
            if len(codigos_personal) == 0:
                print("No hay empleados registrados.")
            else:
                total_bruto = 0
                total_descuento = 0
                total_neto = 0
                for i in range(len(codigos_personal)):
                    descuento = sueldos_personal[i] * tasa_descuento
                    neto = sueldos_personal[i] - descuento
                    total_bruto = total_bruto + sueldos_personal[i]
                    total_descuento = total_descuento + descuento
                    total_neto = total_neto + neto
                    print(f"{codigos_personal[i]} | {nombres_personal[i]} | "
                          f"Bruto: S/ {sueldos_personal[i]:.2f} | "
                          f"Descuento: S/ {descuento:.2f} | Neto: S/ {neto:.2f}")
                print("----------------------------------------------")
                print(f"Total bruto: S/ {total_bruto:.2f}")
                print(f"Total descuentos (13%): S/ {total_descuento:.2f}")
                print(f"Total neto a pagar: S/ {total_neto:.2f}")

        elif opcion == "4":
            # Búsqueda de un empleado por su código
            print("\n--- BUSCAR EMPLEADO ---")
            buscado = input("Ingrese el código del empleado: ").strip().upper()
            encontrado = False
            for i in range(len(codigos_personal)):
                if codigos_personal[i] == buscado:
                    print("Código: " + codigos_personal[i])
                    print("Nombre: " + nombres_personal[i])
                    print("Cargo: " + cargos_personal[i])
                    print(f"Sueldo bruto: S/ {sueldos_personal[i]:.2f}")
                    encontrado = True
            if not encontrado:
                print("No se encontró ningún empleado con ese código.")

        elif opcion == "5":
            print("\nVolviendo al menú principal...")

        else:
            print("\nError: Opción no válida. Por favor ingrese un número del 1 al 5.")
if __name__ == "__main__":
    modulopersonal()