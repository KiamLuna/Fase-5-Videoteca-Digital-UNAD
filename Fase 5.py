

"""
Actividad: Fase 5 - Evaluación Final POA
#Nombre del estudiante: Jafet David Luna Nuñez
#Grupo: 213022_60
#Programa: Ingeniería en sistemas
#Código fuente: Autoría propia


El programa cuenta los títulos que cumplen simultáneamente:
1. Calificación mayor o igual a la mínima establecida.
2. Año de lanzamiento mayor o igual al año límite.
"""

# Matriz del catálogo: [Título, Año, Calificación, Género]

catalogo = [
    ["Spider-Man: No Way Home", 2021, 8.1, "Acción / aventura"],
    ["Dune", 2021, 8.0, "Ciencia ficción"],
    ["Top Gun: Maverick", 2022, 8.2, "Acción / drama"],
    ["The Batman", 2022, 7.8, "Acción / crimen"],
    ["Avatar: The Way of Water", 2022, 7.5, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.2, "Drama / historia"],
    ["Spider-Man: Across the Spider-Verse", 2023, 8.5, "Animación / acción"],
    ["Dune: Part Two", 2024, 8.4, "Ciencia ficción"],
    ["Deadpool & Wolverine", 2024, 7.5, "Acción / comedia"],
    ["Inside Out 2", 2024, 7.5, "Animación / comedia"]
]

# Criterios de búsqueda
CALIFICACION_MINIMA = 8.0
AÑO_LIMITE = 2022


# Función para contar los títulos que cumplen ambos criterios

def contar_titulos_cumplen(matriz, calificacion_minima, anio_limite):
    contador = 0

    for pelicula in matriz:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


# Función para mostrar el catálogo

def mostrar_catalogo(matriz):
    print("\nCATÁLOGO DE LA VIDEOTECA")
    print("-" * 85)
    print(f"{'TÍTULO':42} {'AÑO':6} {'NOTA':6} GÉNERO")
    print("-" * 85)

    for pelicula in matriz:
        print(
            f"{pelicula[0]:42} "
            f"{pelicula[1]:6} "
            f"{pelicula[2]:6.1f} "
            f"{pelicula[3]}"
        )


# Función principal

def main():
    print("SISTEMA DE CONSULTA DE VIDEOTECA DIGITAL")

    mostrar_catalogo(catalogo)

    total = contar_titulos_cumplen(
        catalogo,
        CALIFICACION_MINIMA,
        AÑO_LIMITE
    )

    print("\nCRITERIOS DE BÚSQUEDA")
    print(f"Calificación mínima: {CALIFICACION_MINIMA:.1f}")
    print(f"Año de lanzamiento desde: {AÑO_LIMITE}")

    print("\nRESULTADO")
    print(
        "Cantidad de títulos que cumplen ambos criterios:",
        total
    )


# Ejecutar el programa

if __name__ == "__main__":
    main()
