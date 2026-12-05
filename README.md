# problema-5-fase-5-unad-carlos-ardila
este ejercicio corresponde a la fase 5 de la unad lo cual se debe resolver una matriz registra las horas trabajadas por un equipo durante la semana
def procesar_horas_semanales(matriz_horas):
    """
    Calcula el total de horas semanales por recurso y clasifica su jornada laboral.
    Formato de cada fila: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    """
    resultados = []

    for fila in matriz_horas:
        nombre = fila[0]
        horas_dias = fila[1:]
        total_horas = sum(horas_dias)

        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"

        resultados.append({
            "nombre": nombre,
            "total_horas": total_horas,
            "clasificacion": clasificacion
        })

    return resultados


def main():
    # Matriz con 4 recursos: [Nombre, Lun, Mar, Mié, Jue, Vie]
    matriz_recursos = [
        ["Carlos", 8, 8, 8, 8, 8],       # 40 -> Horario estándar
        ["Leonel", 9, 8.5, 9, 8, 9],  # 43.5 -> Sobretiempo
        ["Nicolas", 7, 8, 7.5, 8, 6],   # 36.5 -> Horario estándar
        ["Luis", 10, 9, 8, 8, 7]      # 42 -> Sobretiempo
    ]

    reporte = procesar_horas_semanales(matriz_recursos)

    print("=== REPORTE SEMANAL DE HORAS TRABAJADAS ===\n")
    for item in reporte:
        print(
            f"Recurso: {item['nombre']} | "
            f"Total de horas: {item['total_horas']} | "
            f"Clasificación: {item['clasificacion']}"
        )


if __name__ == "__main__":
    main()
    
