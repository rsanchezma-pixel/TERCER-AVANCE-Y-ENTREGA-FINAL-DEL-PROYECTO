# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV3
# Integrante: Rony Sánchez Masís (trabajo individual)
# Fecha: 27/11/2026          Versión: 2.0
# Descripción: Sistema integrado Misión Órbita para planificar,
# ejecutar y registrar misiones de exploración espacial.
# ============================================================

# Constantes: destinos, actividades y nombres de recursos/resultados.

DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))

ACTIVIDADES = (("Analizar terreno", 0, 8, 0, 10),
               ("Recolectar muestra", 0, 12, 2, 20),
               ("Realizar observación", 0, 5, 0, 8),
               ("Sobrevolar la zona", 15, 3, 0, 25))

RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")

RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")

RESULTADOS = ("Regreso exitoso", "Regreso interrumpido", "Tripulación varada",
              "No autorizada", "No planificada")


# Constantes de posición: columnas de las matrices y listas.
# Ejemplo: recursos[OXIGENO] equivale a recursos[1].

DES_NOMBRE = 0
DES_DIAS = 1

ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4

COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3

BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2

MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4


# Constantes de consumo y reserva heredadas del primer avance.

CONSUMO_COMBUSTIBLE_DIA = 8
CONSUMO_OXIGENO_TRIPULANTE = 2
CONSUMO_ENERGIA_DIA = 5
CONSUMO_PROVISIONES_TRIPULANTE = 1

TRAYECTOS = 2

RESERVA_COMBUSTIBLE = 10
RESERVA_OXIGENO = 5
ENERGIA_EXPLORACION = 10
RESERVA_PROVISIONES = 3
MARGEN_MINIMO = 10


# ============================================================
# Componente A: presentación y preparación de la misión.
# ============================================================


def mostrar_destinos():

    print("Destinos disponibles:")

    numero = 1

    for destino in DESTINOS:

        print(numero, ". ", destino[DES_NOMBRE],
              " (", destino[DES_DIAS], " días)", sep="")

        numero = numero + 1


def leer_recursos():

    recursos = []

    for recurso in RECURSOS:

        cantidad = int(input("Cantidad disponible de " + str(recurso) + ": "))

        recursos.append(cantidad)

    return recursos


def calcular_requeridos(dias_viaje, tripulantes):

    # Avance 1, ejercicio 1: calcular ida, regreso y reservas.

    combustible_ida = dias_viaje * CONSUMO_COMBUSTIBLE_DIA

    combustible_regreso = dias_viaje * CONSUMO_COMBUSTIBLE_DIA

    combustible_total = combustible_ida + combustible_regreso + RESERVA_COMBUSTIBLE

    dias_totales = dias_viaje * TRAYECTOS

    consumo_oxigeno_diario = tripulantes * CONSUMO_OXIGENO_TRIPULANTE

    consumo_provisiones_diario = tripulantes * CONSUMO_PROVISIONES_TRIPULANTE

    oxigeno_requerido = dias_totales * consumo_oxigeno_diario + RESERVA_OXIGENO

    energia_requerida = dias_totales * CONSUMO_ENERGIA_DIA + ENERGIA_EXPLORACION

    provisiones_requeridas = dias_totales * consumo_provisiones_diario + RESERVA_PROVISIONES

    requeridos = [combustible_total, oxigeno_requerido,
                  energia_requerida, provisiones_requeridas]

    return requeridos


def mostrar_resumen(nombre_mision, nombre_destino, dias_viaje,
                    tripulantes, disponibles, requeridos):

    print("Misión:", nombre_mision)

    print("Destino:", nombre_destino)

    print("Duración del viaje de ida:", dias_viaje, "días")

    print("Tripulantes:", tripulantes)

    for i in range(len(RECURSOS)):

        print(RECURSOS[i].capitalize(), ": disponible ",
              disponibles[i], " | requerido ", requeridos[i], sep="")

    # Avance 1, ejercicio 2: verificar el margen de combustible.

    combustible_adicional = disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]

    print("Margen adicional de combustible:", combustible_adicional, "unidades")

    if combustible_adicional < MARGEN_MINIMO:

        print("Advertencia: el margen adicional de combustible es bajo.")


def autorizar_lanzamiento(disponibles, requeridos):

    # Avance 1, ejercicios 3 y 4: comprobar los cuatro recursos.

    hay_combustible = disponibles[COMBUSTIBLE] >= requeridos[COMBUSTIBLE]

    hay_oxigeno = disponibles[OXIGENO] >= requeridos[OXIGENO]

    hay_energia = disponibles[ENERGIA] >= requeridos[ENERGIA]

    hay_provisiones = disponibles[PROVISIONES] >= requeridos[PROVISIONES]

    if hay_combustible and hay_oxigeno and hay_energia and hay_provisiones:

        autorizado = True

    else:

        autorizado = False

    return autorizado


# ============================================================
# Componente B: consumo del viaje de ida.
# ============================================================


def calcular_consumo_diario(tripulantes):

    consumo_oxigeno_diario = tripulantes * CONSUMO_OXIGENO_TRIPULANTE

    consumo_provisiones_diario = tripulantes * CONSUMO_PROVISIONES_TRIPULANTE

    consumo = [CONSUMO_COMBUSTIBLE_DIA, consumo_oxigeno_diario,
               CONSUMO_ENERGIA_DIA, consumo_provisiones_diario]

    return consumo


def viajar_al_destino(recursos, dias_viaje, tripulantes):

    consumo = calcular_consumo_diario(tripulantes)

    for i in range(len(RECURSOS)):

        recursos[i] = recursos[i] - consumo[i] * dias_viaje

    return recursos


def recursos_alcanzan(recursos, consumo):

    alcanzan = True

    for i in range(len(RECURSOS)):

        if recursos[i] < consumo[i]:

            alcanzan = False

    return alcanzan


def simular_trayecto(recursos, dias, tripulantes):

    consumo = calcular_consumo_diario(tripulantes)

    dias_completados = 0

    puede_continuar = True

    while dias_completados < dias and puede_continuar:

        if recursos_alcanzan(recursos, consumo):

            for i in range(len(RECURSOS)):

                recursos[i] = recursos[i] - consumo[i]

            dias_completados = dias_completados + 1

            print("Día", dias_completados,
                  "| Combustible:", recursos[COMBUSTIBLE],
                  "| Oxígeno:", recursos[OXIGENO],
                  "| Energía:", recursos[ENERGIA],
                  "| Provisiones:", recursos[PROVISIONES])

        else:

            puede_continuar = False

    return dias_completados


def mostrar_recursos(recursos):

    print("Recursos restantes:")

    for i in range(len(RECURSOS)):

        print("- ", RECURSOS[i].capitalize(),
              ": ", recursos[i], " unidades", sep="")


# ============================================================
# Componente C: actividades y bitácora de exploración.
# ============================================================


def mostrar_menu_actividades():

    numero = 1

    for actividad in ACTIVIDADES:

        print(numero, ". ", actividad[ACT_NOMBRE], sep="")

        numero = numero + 1

    print(len(ACTIVIDADES) + 1, ". Finalizar exploración", sep="")


def explorar(recursos):

    # Avance 2, ejercicio 7: repetir el menú y registrar actividades.

    bitacora = []

    continuar_exploracion = True

    while continuar_exploracion:

        mostrar_menu_actividades()

        opcion = int(input("Seleccione una actividad: "))

        if opcion == len(ACTIVIDADES) + 1:

            print("Exploración finalizada por la tripulación.")

            continuar_exploracion = False

        elif opcion >= 1 and opcion <= len(ACTIVIDADES):

            # Obtener el nombre, los costos y los puntos de la actividad.

            actividad = ACTIVIDADES[opcion - 1]

            nombre_actividad = actividad[ACT_NOMBRE]

            costo_combustible = actividad[ACT_COMBUSTIBLE]

            costo_energia = actividad[ACT_ENERGIA]

            costo_provisiones = actividad[ACT_PROVISIONES]

            puntos_actividad = actividad[ACT_PUNTOS]

            hay_combustible = recursos[COMBUSTIBLE] >= costo_combustible

            hay_energia = recursos[ENERGIA] >= costo_energia

            hay_provisiones = recursos[PROVISIONES] >= costo_provisiones

            if hay_combustible and hay_energia and hay_provisiones:

                recursos[COMBUSTIBLE] = recursos[COMBUSTIBLE] - costo_combustible

                recursos[ENERGIA] = recursos[ENERGIA] - costo_energia

                recursos[PROVISIONES] = recursos[PROVISIONES] - costo_provisiones

                numero_actividad = len(bitacora) + 1

                bitacora.append([numero_actividad, nombre_actividad, puntos_actividad])

                print("Actividad realizada: ", nombre_actividad,
                      ". Puntos obtenidos: ", puntos_actividad, sep="")

            else:

                print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")

                continuar_exploracion = False

        else:

            print("Opción no válida.")

    return bitacora


def contar_actividad(bitacora, nombre_actividad):

    cantidad = 0

    for fila in bitacora:

        if fila[BIT_ACTIVIDAD] == nombre_actividad:

            cantidad = cantidad + 1

    return cantidad


def calcular_puntos(bitacora):

    # Acumulador de puntos científicos del ejercicio 7.

    puntos_cientificos = 0

    for fila in bitacora:

        puntos_cientificos = puntos_cientificos + fila[BIT_PUNTOS]

    return puntos_cientificos


def mostrar_resumen_exploracion(bitacora, recursos):

    actividades_realizadas = len(bitacora)

    muestras_recolectadas = contar_actividad(bitacora, "Recolectar muestra")

    puntos_cientificos = calcular_puntos(bitacora)

    print("Actividades realizadas:", actividades_realizadas)

    print("Muestras recolectadas:", muestras_recolectadas)

    print("Puntos científicos:", puntos_cientificos)

    mostrar_recursos(recursos)


# ============================================================
# Componente D: regreso y cálculo de supervivencia.
# ============================================================


def puede_regresar(recursos, dias_viaje):

    # Avance 2, ejercicio 8: comprobar el combustible de regreso.

    combustible_regreso = dias_viaje * CONSUMO_COMBUSTIBLE_DIA

    posible = recursos[COMBUSTIBLE] >= combustible_regreso

    return posible


def calcular_supervivencia(recursos, tripulantes):

    # Avance 2, ejercicio 8: calcular días completos por recurso.

    consumo_oxigeno_diario = tripulantes * CONSUMO_OXIGENO_TRIPULANTE

    consumo_provisiones_diario = tripulantes * CONSUMO_PROVISIONES_TRIPULANTE

    dias_oxigeno = recursos[OXIGENO] // consumo_oxigeno_diario

    dias_energia = recursos[ENERGIA] // CONSUMO_ENERGIA_DIA

    dias_provisiones = recursos[PROVISIONES] // consumo_provisiones_diario

    dias_por_recurso = [dias_oxigeno, dias_energia, dias_provisiones]

    return dias_por_recurso


def obtener_limitantes(dias_por_recurso, minimo):

    limitantes = []

    for i in range(len(RECURSOS_VITALES)):

        if dias_por_recurso[i] == minimo:

            limitantes.append(RECURSOS_VITALES[i])

    return limitantes


def regresar(recursos, dias_viaje, tripulantes):

    print("=== REGRESO ===")

    if puede_regresar(recursos, dias_viaje):

        dias_completados = simular_trayecto(recursos, dias_viaje, tripulantes)

        if dias_completados == dias_viaje:

            print("La tripulación regresó exitosamente a la Tierra.")

            mostrar_recursos(recursos)

            resultado = RESULTADOS[0]

        else:

            print("El regreso se interrumpió en el día ",
                  dias_completados + 1, ".", sep="")

            consumo = calcular_consumo_diario(tripulantes)

            for i in range(len(RECURSOS)):

                if recursos[i] < consumo[i]:

                    print("Recurso insuficiente:", RECURSOS[i])

            print("La tripulación no completó el regreso.")

            resultado = RESULTADOS[1]

    else:

        print("La tripulación quedó varada en el destino.")

        dias_por_recurso = calcular_supervivencia(recursos, tripulantes)

        for i in range(len(RECURSOS_VITALES)):

            print("Días por ", RECURSOS_VITALES[i],
                  ": ", dias_por_recurso[i], sep="")

        supervivencia_estimada = min(dias_por_recurso)

        limitantes = obtener_limitantes(dias_por_recurso, supervivencia_estimada)

        print("Supervivencia estimada:", supervivencia_estimada, "días")

        print("Recurso(s) limitante(s):", ", ".join(limitantes))

        resultado = RESULTADOS[2]

    return resultado


# ============================================================
# Componente E: reporte y ordenamiento de la bitácora.
# ============================================================


def obtener_puntos_actividad(fila):

    puntos = fila[BIT_PUNTOS]

    return puntos


def ordenar_bitacora(bitacora):

    # Ordenar de mayor a menor puntaje sin modificar la bitácora original.

    ordenada = sorted(bitacora, key=obtener_puntos_actividad, reverse=True)

    return ordenada


def mostrar_reporte(mision, bitacora):

    print("=== REPORTE FINAL ===")

    print("Misión:", mision[MIS_NOMBRE])

    print("Destino:", mision[MIS_DESTINO])

    print("Resultado:", mision[MIS_RESULTADO])

    print("Puntos científicos:", mision[MIS_PUNTOS])

    print("Bitácora de exploración (de mayor a menor puntaje):")

    if len(bitacora) == 0:

        print("Sin actividades registradas.")

    else:

        ordenada = ordenar_bitacora(bitacora)

        for fila in ordenada:

            print("#", fila[BIT_NUMERO], " ", fila[BIT_ACTIVIDAD],
                  " - ", fila[BIT_PUNTOS], " puntos", sep="")


def ejecutar_mision(numero):

    print("=== PLANIFICACIÓN ===")

    nombre_mision = input("Nombre de la misión: ")

    tripulantes = int(input("Cantidad de tripulantes: "))

    mostrar_destinos()

    opcion = int(input("Seleccione un destino: "))

    bitacora = []

    nombre_destino = "Ninguno"

    resultado = RESULTADOS[4]

    if opcion < 1 or opcion > len(DESTINOS):

        print("Opción de destino no válida. La misión no puede planificarse.")

    else:

        destino = DESTINOS[opcion - 1]

        nombre_destino = destino[DES_NOMBRE]

        dias_viaje = destino[DES_DIAS]

        recursos = leer_recursos()

        requeridos = calcular_requeridos(dias_viaje, tripulantes)

        mostrar_resumen(nombre_mision, nombre_destino, dias_viaje,
                        tripulantes, recursos, requeridos)

        if autorizar_lanzamiento(recursos, requeridos):

            print("Lanzamiento autorizado.")

            print("=== VIAJE DE IDA ===")

            recursos = viajar_al_destino(recursos, dias_viaje, tripulantes)

            print("La nave llegó a", nombre_destino, "en", dias_viaje, "días.")

            mostrar_recursos(recursos)

            print("=== EXPLORACIÓN ===")

            bitacora = explorar(recursos)

            mostrar_resumen_exploracion(bitacora, recursos)

            resultado = regresar(recursos, dias_viaje, tripulantes)

        else:

            print("Lanzamiento no autorizado. La misión debe ser revisada.")

            resultado = RESULTADOS[3]

    puntos_cientificos = calcular_puntos(bitacora)

    mision = [numero, nombre_mision, nombre_destino,
              resultado, puntos_cientificos]

    mostrar_reporte(mision, bitacora)

    return mision


# ============================================================
# Componente F: menú e historial de múltiples misiones.
# ============================================================


def mostrar_menu_principal():

    print("===== MISIÓN ÓRBITA =====")

    print("1. Planificar y ejecutar una misión")

    print("2. Ver historial de misiones")

    print("3. Salir")


def obtener_puntos_mision(mision):

    puntos = mision[MIS_PUNTOS]

    return puntos


def ordenar_historial(historial):

    # Ordenar las misiones de mayor a menor puntaje.

    ordenado = sorted(historial, key=obtener_puntos_mision, reverse=True)

    return ordenado


def linea_mision(mision):

    linea = ("#" + str(mision[MIS_NUMERO]) +
             " " + str(mision[MIS_NOMBRE]) +
             " | " + str(mision[MIS_DESTINO]) +
             " | " + str(mision[MIS_RESULTADO]) +
             " | " + str(mision[MIS_PUNTOS]) + " puntos")

    return linea


def mostrar_historial(historial):

    print("=== HISTORIAL DE MISIONES ===")

    if len(historial) == 0:

        print("No hay misiones registradas.")

    else:

        ordenado = ordenar_historial(historial)

        for mision in ordenado:

            print(linea_mision(mision))


def main():

    historial = []

    continuar = True

    while continuar:

        mostrar_menu_principal()

        opcion = int(input("Seleccione una opción: "))

        if opcion == 1:

            mision = ejecutar_mision(len(historial) + 1)

            historial.append(mision)

        elif opcion == 2:

            mostrar_historial(historial)

        elif opcion == 3:

            continuar = False

        else:

            print("Opción no válida.")

    print("Fin del sistema Misión Órbita.")


main()
