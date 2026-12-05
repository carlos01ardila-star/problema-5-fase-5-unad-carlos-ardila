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
