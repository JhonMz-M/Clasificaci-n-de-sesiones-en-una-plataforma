"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación
Problema 1: Clasificación del nivel de compromiso de sesiones de clientes.
Estudiante: Jhon Edison Marroquin Mendez
Grupo: 213022_1035

Cada fila de la matriz contiene:
[ID del cliente, duración de la sesión en segundos, número de clics]
"""

def clasificar_sesion(duracion, clics):
    """Devuelve el nivel de compromiso de una sesión."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """Recorre la matriz y muestra el ID y la clasificación de cada cliente."""
    print("\nINFORME DE NIVEL DE COMPROMISO DE SESIONES")
    print("-" * 48)
    print("{:<12} {:<18}".format("ID CLIENTE", "CLASIFICACIÓN"))
    print("-" * 48)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = clasificar_sesion(duracion, clics)
        print("{:<12} {:<18}".format(id_cliente, clasificacion))

    print("-" * 48)


def main():
    # Matriz de datos de prueba: [ID, duración en segundos, número de clics]
    matriz_sesiones = [
        ["C001", 240, 12],
        ["C002", 45, 5],
        ["C003", 120, 2],
        ["C004", 150, 6],
        ["C005", 181, 9],
        ["C006", 180, 9],
        ["C007", 200, 8],
        ["C008", 60, 3],
        ["C009", 59, 2],
        ["C010", 300, 2]
    ]

    generar_informe(matriz_sesiones)


if __name__ == "__main__":
    main()
