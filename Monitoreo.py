# ============================================================
# TRABAJO PARCIAL - FUNDAMENTOS DE PROGRAMACIÓN 1
# Caso: Mifarma - Control de caídas de servicios informáticos
# ALTERNATIVA 2: Registro continuo con estructura while
# ============================================================
# A diferencia de la Alternativa 1 (cantidad fija con for), aquí el
# usuario NO indica cuántas verificaciones hará: el programa sigue
# registrando mientras el usuario responda "s" a "¿Desea registrar otra?".
# Además analiza las caídas consecutivas para detectar fallas graves.


def modulomonitoreo():
    print("=== MONITOREO DE SERVICIOS INFORMÁTICOS - MIFARMA (Alternativa 2) ===")
    print()

    # ==========================================================
    # a. ENTRADA
    # ==========================================================
    # - Nombre del servicio
    # - Estado del servicio en cada verificación (1 = Operativo, 2 = Caído)
    # - Respuesta "s" / "n" para continuar o terminar

    # Paso 1: Solicita el nombre del servicio (no puede quedar vacío)
    servicio = input("Nombre del servicio a verificar (ej. Sistema de ventas): ")
    while servicio.strip() == "":
        print("El nombre no puede estar vacío.")
        servicio = input("Nombre del servicio a verificar (ej. Sistema de ventas): ")

    # Contadores del proceso
    total = 0
    correctas = 0
    interrupciones = 0
    seguidas = 0          # caídas consecutivas actuales
    max_seguidas = 0      # mayor cantidad de caídas consecutivas

    # Paso 2: Estructura repetitiva while (se ejecuta al menos una vez)
    continuar = "s"
    print()
    while continuar == "s":
        total = total + 1
        print("Verificación", total)
        estado = input("Estado del servicio (1 = Operativo, 2 = Caído): ")

        # validación: solo se acepta 1 o 2
        while estado != "1" and estado != "2":
            print("Dato no válido. Escriba 1 o 2.")
            estado = input("Estado del servicio (1 = Operativo, 2 = Caído): ")

        # Paso 3: Si está operativo, aumenta correctas y reinicia la racha de caídas
        if estado == "1":
            correctas = correctas + 1
            seguidas = 0
        # Paso 4: Si está caído, aumenta interrupciones y la racha de caídas
        else:
            interrupciones = interrupciones + 1
            seguidas = seguidas + 1
            if seguidas > max_seguidas:
                max_seguidas = seguidas

        # Paso 5: Pregunta si desea registrar otra verificación
        continuar = input("¿Desea registrar otra verificación? (s/n): ").lower()
        while continuar != "s" and continuar != "n":
            print("Dato no válido. Escriba s o n.")
            continuar = input("¿Desea registrar otra verificación? (s/n): ").lower()
        print()

    # Paso 6: Calcula el porcentaje de disponibilidad (total siempre es >= 1)
    disponibilidad = round(correctas / total * 100, 2)

    # Paso 7: Analiza los resultados para identificar interrupciones frecuentes
    if interrupciones == 0:
        presento = "No"
        mensaje = "No se presentaron interrupciones. El servicio es estable."
    elif disponibilidad >= 95:
        presento = "Sí"
        mensaje = "Hubo interrupciones ocasionales. Se recomienda seguir monitoreando."
    elif disponibilidad >= 80:
        presento = "Sí"
        mensaje = "Hubo interrupciones frecuentes. Se recomienda revisar servidores y conexión."
    else:
        presento = "Sí"
        mensaje = "Estado crítico. Se recomienda activar el plan de contingencia."

    # Análisis adicional: caídas consecutivas (posible falla grave)
    if max_seguidas >= 3:
        alerta = "ALERTA: se detectaron 3 o más caídas seguidas. Posible falla grave."
    else:
        alerta = "Sin caídas consecutivas graves."

    # ==========================================================
    # c. SALIDA
    # ==========================================================
    print("=========== RESULTADOS ===========")
    print("Servicio evaluado:", servicio)
    print("Total de verificaciones realizadas:", total)
    print("Verificaciones correctas:", correctas)
    print("Interrupciones registradas:", interrupciones)
    print("Máximo de caídas consecutivas:", max_seguidas)
    print("Disponibilidad del servicio:", disponibilidad, "%")
    print("¿El servicio presentó interrupciones?:", presento)
    print("Conclusión:", mensaje)
    print("Análisis de caídas:", alerta)

