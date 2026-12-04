
# PROBLEMA 5: CALCULO DE HORAS SEMANALES
# Curso: Fundamentos de Programacion - UNAD

# Matriz con cuatro recursos y horas de lunes a viernes
recursos = [
    ["Ana Garcia", 8, 8, 8, 8, 9],
    ["Luis Perez", 8, 8, 8, 8, 8],
    ["Marta Lopez", 7, 8, 7, 8, 8],
    ["Carlos Ruiz", 10, 9, 8, 9, 8]
]

# Funcion para calcular y clasificar las horas
def calcular_jornada(recurso):
    total_horas = 0

    for i in range(1, 6):
        total_horas += recurso[i]

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Presentacion del informe
print("==============================================")
print("          INFORME DE HORAS SEMANALES")
print("==============================================")

print("{:<20} {:<15} {}".format(
    "Recurso", "Total horas", "Clasificacion"
))

print("----------------------------------------------")

for recurso in recursos:
    total, clasificacion = calcular_jornada(recurso)

    print("{:<20} {:<15} {}".format(
        recurso[0], total, clasificacion
    ))

print("==============================================")
print("Proceso finalizado correctamente.")
