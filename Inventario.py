# MÓDULO 1: REGISTRO DE PRODUCTOS Y CONTROL DE INVENTARIO - MIFARMA
# Responsable: Yadiel Vivanco - Módulo de Inventario

def moduloinventario(codigos, nombres, stocks, stock_minimos):
    opcion = ""
    while opcion != "4":
        print("\n=== MÓDULO 1: REGISTRO Y CONTROL DE INVENTARIO ===")
        print("1. Registrar nuevo medicamento")
        print("2. Actualizar stock (Ingreso / Salida)")
        print("3. Reporte de inventario y alertas de stock crítico")
        print("4. Volver al menú principal")
        opcion = input("Seleccione una opción (1-4): ").strip()

        # OPCIÓN 1: REGISTRO CON VALIDACIÓN DE CADENAS Y DUPLICADOS

        if opcion == "1":
            print("\n--- Registro de Nuevo Medicamento ---")
            codigo_valido = False
            while not codigo_valido:
                codigo = input("Código (formato MED-XXX, ej. MED-004): ").strip().upper()
                if len(codigo) != 7 or codigo[:4] != "MED-" or not codigo[4:].isdigit():
                    print("Error: El código debe tener formato MED-XXX con 3 números al final.")
                elif codigo in codigos:
                    print("Error: Ese código ya se encuentra registrado.")
                else:
                    codigo_valido = True

            nombre = input("Nombre del medicamento: ").strip().upper()
            while nombre == "" or nombre in nombres:
                if nombre == "":
                    print("Error: El nombre no puede estar vacío.")
                else:
                    print("Error: Ese medicamento ya existe en el catálogo.")
                nombre = input("Nombre del medicamento: ").strip().upper()

            stock_txt = input("Stock inicial (unidades): ").strip()
            while not stock_txt.isdigit():
                print("Error: Ingrese un número entero válido (0 o mayor).")
                stock_txt = input("Stock inicial (unidades): ").strip()
            stock = int(stock_txt)

            minimo_txt = input("Stock mínimo para alerta: ").strip()
            while not minimo_txt.isdigit() or int(minimo_txt) <= 0:
                print("Error: Ingrese un número entero mayor que 0.")
                minimo_txt = input("Stock mínimo para alerta: ").strip()
            minimo = int(minimo_txt)

            codigos.append(codigo)
            nombres.append(nombre)
            stocks.append(stock)
            stock_minimos.append(minimo)
            print("Medicamento registrado correctamente:", codigo, "-", nombre)

        # OPCIÓN 2: BÚSQUEDA POR CADENA Y ACTUALIZACIÓN DE STOCK
   
        elif opcion == "2":
            print("\n--- Actualización de Stock ---")
            busqueda = input("Ingrese código o parte del nombre a buscar: ").strip().upper()
            while busqueda == "":
                busqueda = input("Ingrese un texto válido para buscar: ").strip().upper()

            indice_encontrado = -1
            for i in range(len(codigos)):
                if busqueda == codigos[i] or busqueda in nombres[i]:
                    indice_encontrado = i
                    break

            if indice_encontrado == -1:
                print("No se encontró ningún medicamento con ese criterio.")
            else:
                print("Producto encontrado:", codigos[indice_encontrado], "-", nombres[indice_encontrado])
                print("Stock actual:", stocks[indice_encontrado], "unidades")
                tipo = input("Tipo de movimiento (1 = Ingreso, 2 = Salida/Merma): ").strip()
                while tipo != "1" and tipo != "2":
                    tipo = input("Dato no válido. Escriba 1 (Ingreso) o 2 (Salida): ").strip()

                cant_txt = input("Cantidad de unidades: ").strip()
                while not cant_txt.isdigit() or int(cant_txt) <= 0:
                    cant_txt = input("Ingrese una cantidad entera mayor que 0: ").strip()
                cantidad = int(cant_txt)

                if tipo == "1":
                    stocks[indice_encontrado] = stocks[indice_encontrado] + cantidad
                    print("Ingreso registrado. Nuevo stock:", stocks[indice_encontrado])
                else:
                    if cantidad > stocks[indice_encontrado]:
                        print("Operación cancelada: stock insuficiente para realizar la salida.")
                    else:
                        stocks[indice_encontrado] = stocks[indice_encontrado] - cantidad
                        print("Salida registrada. Nuevo stock:", stocks[indice_encontrado])

        # OPCIÓN 3: REPORTE E INDICADORES DE STOCK CRÍTICO
        
        elif opcion == "3":
            print("\n========= REPORTE DE INVENTARIO =========")
            total_unidades = 0
            productos_criticos = 0

            for i in range(len(codigos)):
                total_unidades = total_unidades + stocks[i]
                if stocks[i] <= stock_minimos[i]:
                    estado = "STOCK CRÍTICO (Reponer)"
                    productos_criticos = productos_criticos + 1
                else:
                    estado = "ÓPTIMO"

                print(codigos[i], "|", nombres[i], "| Stock:", stocks[i],
                      "| Mín:", stock_minimos[i], "| Estado:", estado)

            porcentaje_riesgo = round((productos_criticos / len(codigos)) * 100, 2)
            print("-------------------------------------------------------")
            print("Total de productos registrados:", len(codigos))
            print("Total de unidades en almacén:", total_unidades)
            print("Productos en estado crítico:", productos_criticos)
            print("Porcentaje de catálogo con riesgo de quiebre:", porcentaje_riesgo, "%")

        elif opcion == "4":
            print("Saliendo del módulo de inventario...")
        else:
            print("Opción no válida. Intente nuevamente.")


# Prueba individual (para ejecutar y tomar capturas de tu módulo)
if __name__ == "__main__":
    codigos_prueba = ["MED-001", "MED-002", "MED-003"]
    nombres_prueba = ["PARACETAMOL 500MG", "IBUPROFENO 400MG", "AMOXICILINA 500MG"]
    stocks_prueba = [45, 8, 12]
    minimos_prueba = [20, 15, 15]
    moduloinventario(codigos_prueba, nombres_prueba, stocks_prueba, minimos_prueba)
