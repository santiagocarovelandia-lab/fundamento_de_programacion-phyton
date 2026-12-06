
# Matriz de horas trabajadas de toda la semana
recursos = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Maria", 7, 8, 8, 7, 8],
    ["Andres", 9, 9, 8, 9, 9],
    ["Laura", 6, 7, 8, 7, 8]
]

# Funcion para calcular y clasificar las horas trabajadas en toda la semana
def calcular_jornada(recurso):
    total = sum(recurso[1:6])

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion


# Mostrar resultados
print("REPORTE DE HORAS SEMANALES")
print("--------------------------------")

for recurso in recursos:
    total, clasificacion = calcular_jornada(recurso)

    print("Nombre:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("--------------------------------")
