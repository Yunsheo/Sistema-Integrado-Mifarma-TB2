# TRABAJO PARCIAL - FUNDAMENTOS DE PROGRAMACIÓN 1
# Caso: Mifarma - Control de caídas de servicios informáticos
# ALTERNATIVA 3: Monitoreo de varios servicios (bucles anidados y listas)

def clasificar(disponibilidad, interrupciones):
    """Devuelve el mensaje de conclusión según la disponibilidad."""
    if interrupciones == 0:
        return "Estable. No se presentaron interrupciones."
    elif disponibilidad >= 95:
        return "Interrupciones ocasionales. Seguir monitoreando."
    elif disponibilidad >= 80:
        return "Interrupciones frecuentes. Revisar servidores y conexión."
    else:
        return "Estado crítico. Activar el plan de contingencia."


def modulomonitoreo():
    print("=== MONITOREO DE SERVICIOS INFORMÁTICOS - MIFARMA (Alternativa 3) ===")
    print()

    # ==========================================================
    # a. ENTRADA
    # ==========================================================
    # - Cantidad de servicios a evaluar
    # - Nombre de cada servicio
    # - Cantidad de verificaciones de cada servicio
    # - Estado en cada verificación (1 = Operativo, 2 = Caído)

    # Listas para guardar los resultados de cada servicio
    nombres = []
    totales = []
    caidas = []
    disponibilidades = []

    # Paso 1: Solicita la cantidad de servicios (debe ser mayor que 0)
    cantidad_servicios = int(input("Cantidad de servicios a evaluar: "))
    while cantidad_servicios <= 0:
        print("La cantidad debe ser mayor que 0.")
        cantidad_servicios = int(input("Cantidad de servicios a evaluar: "))

    # ==========================================================
    # b. PROCESOS
    # ==========================================================
    # Paso 2: Bucle externo: se repite una vez por cada servicio
    for s in range(1, cantidad_servicios + 1):
        print()
        print("--- Servicio", s, "de", cantidad_servicios, "---")
        nombre = input("Nombre del servicio (ej. Sistema de ventas): ")
        while nombre.strip() == "":
            print("El nombre no puede estar vacío.")
            nombre = input("Nombre del servicio (ej. Sistema de ventas): ")

        cantidad = int(input("Cantidad de verificaciones: "))
        while cantidad <= 0:
            print("La cantidad debe ser mayor que 0.")
            cantidad = int(input("Cantidad de verificaciones: "))

        correctas = 0
        interrupciones = 0

        # Paso 3: Bucle interno: se repite una vez por cada verificación
        for i in range(1, cantidad + 1):
            estado = input("Verificación " + str(i) + " (1 = Operativo, 2 = Caído): ")
            while estado != "1" and estado != "2":
                print("Dato no válido. Escriba 1 o 2.")
                estado = input("Verificación " + str(i) + " (1 = Operativo, 2 = Caído): ")

            # Paso 4 y 5: actualiza los contadores
            if estado == "1":
                correctas = correctas + 1
            else:
                interrupciones = interrupciones + 1

        # Paso 6: Calcula la disponibilidad y guarda los datos en las listas
        disponibilidad = round(correctas / cantidad * 100, 2)
        nombres.append(nombre)
        totales.append(cantidad)
        caidas.append(interrupciones)
        disponibilidades.append(disponibilidad)

    # Paso 7: Analiza todos los servicios y busca el que requiere más atención
    peor = 0
    mejor = 0
    total_verificaciones = 0
    total_caidas = 0
    for k in range(len(nombres)):
        total_verificaciones = total_verificaciones + totales[k]
        total_caidas = total_caidas + caidas[k]
        if disponibilidades[k] < disponibilidades[peor]:
            peor = k
        if disponibilidades[k] > disponibilidades[mejor]:
            mejor = k

    disponibilidad_global = round(
        (total_verificaciones - total_caidas) / total_verificaciones * 100, 2
    )

    # ==========================================================
    # c. SALIDA
    # ==========================================================
    print()
    print("=========== RESULTADOS POR SERVICIO ===========")
    for k in range(len(nombres)):
        print("Servicio:", nombres[k])
        print("  Verificaciones:", totales[k])
        print("  Verificaciones correctas:", totales[k] - caidas[k])
        print("  Verificaciones con fallas:", caidas[k])
        print("  Disponibilidad:", disponibilidades[k], "%")
        print("  Conclusión:", clasificar(disponibilidades[k], caidas[k]))
        print()

    print("=========== RESUMEN GENERAL ===========")
    print("Servicios evaluados:", len(nombres))
    print("Total de verificaciones:", total_verificaciones)
    print("Total de interrupciones:", total_caidas)
    print("Disponibilidad global:", disponibilidad_global, "%")
    if len(nombres) == 1:
        print("Se evaluó un solo servicio; no corresponde comparar servicios.")
        if total_caidas == 0:
            print("No se registraron caídas.")
        else:
            print("El servicio evaluado presenta fallas y requiere revisión.")
    elif disponibilidades[mejor] == disponibilidades[peor]:
        print("Todos los servicios tienen la misma disponibilidad:",
              disponibilidades[mejor], "%")
        if total_caidas == 0:
            print("No se registraron caídas.")
        else:
            print("Según la disponibilidad, todos tienen la misma prioridad de revisión.")
    else:
        print("Servicio más estable:", nombres[mejor],
              "(", disponibilidades[mejor], "% )")
        print("Servicio que requiere atención primero:", nombres[peor],
              "(", disponibilidades[peor], "% )")


if __name__ == "__main__":
    modulomonitoreo()
