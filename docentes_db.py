"""
Base de Datos de Docentes - Escuela Nº8038 "María Bicecci"
Programa para gestionar y ordenar docentes según antigüedad.
"""


def obtener_docentes():
    """Retorna la lista de docentes titulares y reemplazantes con su antigüedad."""
    titulares = [
        {"apellido": "ABBONIZIO", "nombre": "Noelia Edith", "antig_anios": 11, "antig_meses": 8},
        {"apellido": "ALARCON", "nombre": "Maria Soledad", "antig_anios": 16, "antig_meses": 10},
        {"apellido": "AMADO", "nombre": "Laura Mariela", "antig_anios": 6, "antig_meses": 10},
        {"apellido": "BERNABE", "nombre": "Julieta Maria", "antig_anios": 21, "antig_meses": 0},
        {"apellido": "BLUHN", "nombre": "Verónica", "antig_anios": 4, "antig_meses": 10},
        {"apellido": "BRAIDOT", "nombre": "Marcelo Ruben", "antig_anios": 27, "antig_meses": 7},
        {"apellido": "BRAIDOT", "nombre": "María Soledad", "antig_anios": 15, "antig_meses": 3},
        {"apellido": "BRANDAN", "nombre": "Gabriela Isabel", "antig_anios": 27, "antig_meses": 8},
        {"apellido": "BRET", "nombre": "Beatriz", "antig_anios": 15, "antig_meses": 0},
        {"apellido": "BRIZUELA", "nombre": "Aurora Maria De Las Nieves", "antig_anios": 13, "antig_meses": 11},
        {"apellido": "CAMOLETTO", "nombre": "Hernán Roberto", "antig_anios": 24, "antig_meses": 9},
        {"apellido": "CAPALDI", "nombre": "Nahuel", "antig_anios": 6, "antig_meses": 9},
        {"apellido": "CARA", "nombre": "Cecilia María del V.", "antig_anios": 16, "antig_meses": 8},
        {"apellido": "CHEMINI", "nombre": "Estela Silvina", "antig_anios": 31, "antig_meses": 1},
        {"apellido": "CIANCIARDO", "nombre": "Cintia Georgina", "antig_anios": 18, "antig_meses": 7},
        {"apellido": "CÓ", "nombre": "Mara Lorena", "antig_anios": 10, "antig_meses": 5},
        {"apellido": "COLAZO", "nombre": "Claudio Darío", "antig_anios": 15, "antig_meses": 3},
        {"apellido": "CUEVAS", "nombre": "Transito", "antig_anios": 8, "antig_meses": 9},
        {"apellido": "DE SALVIA DELENVERT", "nombre": "Estefanía", "antig_anios": 7, "antig_meses": 10},
        {"apellido": "ENRIQUE", "nombre": "Cintia Giselle", "antig_anios": 19, "antig_meses": 4},
        {"apellido": "ESPINOSA", "nombre": "Sofía Belén", "antig_anios": 4, "antig_meses": 3},
        {"apellido": "FERRETTI", "nombre": "Federico Emiliano", "antig_anios": 18, "antig_meses": 9},
        {"apellido": "GARCIA PUIGRREDON", "nombre": "Sebastian", "antig_anios": 21, "antig_meses": 6},
        {"apellido": "GARDELLA GONZALEZ", "nombre": "Franco A.", "antig_anios": 22, "antig_meses": 1},
        {"apellido": "GAUNA", "nombre": "Fabiana Laura", "antig_anios": 15, "antig_meses": 9},
        {"apellido": "GHIONE", "nombre": "Lucía", "antig_anios": 20, "antig_meses": 10},
        {"apellido": "GIACOMELLI", "nombre": "Romina Soledad", "antig_anios": 4, "antig_meses": 2},
        {"apellido": "GRAF", "nombre": "Eugenia", "antig_anios": 4, "antig_meses": 0},
        {"apellido": "LESIGNOLI", "nombre": "Yamila Lina", "antig_anios": 3, "antig_meses": 7},
        {"apellido": "LOPEZ", "nombre": "Andrea Ines", "antig_anios": 12, "antig_meses": 10},
        {"apellido": "LÓPEZ", "nombre": "Yamile Inés", "antig_anios": 5, "antig_meses": 1},
        {"apellido": "MAMANI", "nombre": "Julieta Patricia", "antig_anios": 3, "antig_meses": 6},
        {"apellido": "MAMANI", "nombre": "Nicolas Pablo", "antig_anios": 21, "antig_meses": 5},
        {"apellido": "MANGIANTE", "nombre": "Maria Jose", "antig_anios": 2, "antig_meses": 0},
        {"apellido": "MANSO", "nombre": "Laura Elena", "antig_anios": 27, "antig_meses": 6},
        {"apellido": "MARQUEZ", "nombre": "Virginia", "antig_anios": 3, "antig_meses": 11},
        {"apellido": "MARTINEZ", "nombre": "Laureano Carlos", "antig_anios": 17, "antig_meses": 3},
        {"apellido": "MIRANDA", "nombre": "Iohana Gabriela", "antig_anios": 12, "antig_meses": 11},
        {"apellido": "MUÑOZ ROMANO", "nombre": "Nuria", "antig_anios": 12, "antig_meses": 11},
        {"apellido": "OJEDA", "nombre": "Luciano Gabriel", "antig_anios": 10, "antig_meses": 5},
        {"apellido": "OLIACCI", "nombre": "Mariangeles", "antig_anios": 15, "antig_meses": 3},
        {"apellido": "PALANDRI", "nombre": "Eliana", "antig_anios": 4, "antig_meses": 7},
        {"apellido": "PECORARO", "nombre": "Luciano Javier", "antig_anios": 12, "antig_meses": 1},
        {"apellido": "PEREZ PERCONTI", "nombre": "Laura Irene", "antig_anios": 14, "antig_meses": 7},
        {"apellido": "PORCAR", "nombre": "Carolina Alejandra", "antig_anios": 20, "antig_meses": 6},
        {"apellido": "PUCHETTA", "nombre": "Silvia Soledad", "antig_anios": 19, "antig_meses": 10},
        {"apellido": "RAMIREZ", "nombre": "Maria Del Valle", "antig_anios": 37, "antig_meses": 1},
        {"apellido": "RODRIGUEZ", "nombre": "Analia Eva", "antig_anios": 21, "antig_meses": 5},
        {"apellido": "ROJAS", "nombre": "Sandra Elizabet", "antig_anios": 17, "antig_meses": 2},
        {"apellido": "SARACENI", "nombre": "Matias Guillermo", "antig_anios": 11, "antig_meses": 4},
        {"apellido": "SCARANO", "nombre": "Giuliana Micaela", "antig_anios": 2, "antig_meses": 8},
        {"apellido": "SIVORI", "nombre": "María Florencia", "antig_anios": 23, "antig_meses": 4},
        {"apellido": "SOSA", "nombre": "Guillermo Hernan", "antig_anios": 13, "antig_meses": 9},
        {"apellido": "TAMBORINI", "nombre": "Leticia Rosana", "antig_anios": 13, "antig_meses": 9},
        {"apellido": "TROIANO", "nombre": "Mario Emilio", "antig_anios": 33, "antig_meses": 10},
        {"apellido": "VEGA", "nombre": "Virginia Ines", "antig_anios": 16, "antig_meses": 8},
        {"apellido": "VITALI", "nombre": "Gerardo Leonel", "antig_anios": 11, "antig_meses": 7},
        {"apellido": "ZARATE", "nombre": "Sebastian Gabriel", "antig_anios": 6, "antig_meses": 10},
    ]

    reemplazantes = [
        {"apellido": "DE PRINZIO", "nombre": "Juan Elías", "antig_anios": 4, "antig_meses": 10},
        {"apellido": "LESIGNOLI", "nombre": "Yamila Lina", "antig_anios": 3, "antig_meses": 7},
    ]

    return titulares, reemplazantes


def antiguedad_total_meses(docente):
    """Convierte la antigüedad a meses totales para facilitar la comparación."""
    return docente["antig_anios"] * 12 + docente["antig_meses"]


def formatear_antiguedad(docente):
    """Formatea la antigüedad como texto legible."""
    anios = docente["antig_anios"]
    meses = docente["antig_meses"]
    if anios == 1:
        texto_anios = "1 año"
    else:
        texto_anios = f"{anios} años"
    if meses == 1:
        texto_meses = "1 mes"
    else:
        texto_meses = f"{meses} meses"
    return f"{texto_anios}, {texto_meses}"


def mostrar_docentes(docentes, titulo):
    """Muestra la lista de docentes en formato tabla."""
    print(f"\n{'=' * 80}")
    print(f"  {titulo}")
    print(f"{'=' * 80}")
    print(f"  {'Nº':<5} {'Apellido':<25} {'Nombre':<25} {'Antigüedad':<20}")
    print(f"  {'-' * 5} {'-' * 25} {'-' * 25} {'-' * 20}")
    for i, d in enumerate(docentes, 1):
        print(f"  {i:<5} {d['apellido']:<25} {d['nombre']:<25} {formatear_antiguedad(d):<20}")
    print(f"{'=' * 80}")


def ordenar_por_antiguedad(docentes, descendente=True):
    """Ordena la lista de docentes por antigüedad."""
    return sorted(docentes, key=antiguedad_total_meses, reverse=descendente)


def buscar_docente(docentes, texto):
    """Busca docentes por apellido o nombre (búsqueda parcial, sin distinción de mayúsculas)."""
    texto = texto.lower()
    return [d for d in docentes if texto in d["apellido"].lower() or texto in d["nombre"].lower()]


def menu_principal():
    """Muestra el menú principal y gestiona la interacción con el usuario."""
    titulares, reemplazantes = obtener_docentes()
    todos = titulares + reemplazantes

    while True:
        print("\n" + "=" * 80)
        print("  ESCUELA Nº8038 'MARÍA BICECCI'")
        print("  BASE DE DATOS DE DOCENTES")
        print("=" * 80)
        print()
        print("  1. Ver todos los docentes (orden alfabético)")
        print("  2. Ordenar por antigüedad: MAYOR a MENOR")
        print("  3. Ordenar por antigüedad: MENOR a MAYOR")
        print("  4. Ver solo docentes TITULARES")
        print("  5. Ver solo docentes REEMPLAZANTES")
        print("  6. Buscar docente por apellido o nombre")
        print("  0. Salir")
        print()

        opcion = input("  Seleccione una opción: ").strip()

        if opcion == "1":
            ordenados = sorted(todos, key=lambda d: (d["apellido"], d["nombre"]))
            mostrar_docentes(ordenados, "TODOS LOS DOCENTES - Orden Alfabético")

        elif opcion == "2":
            ordenados = ordenar_por_antiguedad(todos, descendente=True)
            mostrar_docentes(ordenados, "TODOS LOS DOCENTES - Mayor a Menor Antigüedad")

        elif opcion == "3":
            ordenados = ordenar_por_antiguedad(todos, descendente=False)
            mostrar_docentes(ordenados, "TODOS LOS DOCENTES - Menor a Mayor Antigüedad")

        elif opcion == "4":
            print("\n  a. Alfabético")
            print("  b. Mayor a menor antigüedad")
            print("  c. Menor a mayor antigüedad")
            sub = input("  Seleccione orden: ").strip().lower()
            if sub == "a":
                ordenados = sorted(titulares, key=lambda d: (d["apellido"], d["nombre"]))
                mostrar_docentes(ordenados, "DOCENTES TITULARES - Orden Alfabético")
            elif sub == "b":
                ordenados = ordenar_por_antiguedad(titulares, descendente=True)
                mostrar_docentes(ordenados, "DOCENTES TITULARES - Mayor a Menor Antigüedad")
            elif sub == "c":
                ordenados = ordenar_por_antiguedad(titulares, descendente=False)
                mostrar_docentes(ordenados, "DOCENTES TITULARES - Menor a Mayor Antigüedad")
            else:
                print("  Opción no válida.")

        elif opcion == "5":
            print("\n  a. Alfabético")
            print("  b. Mayor a menor antigüedad")
            print("  c. Menor a mayor antigüedad")
            sub = input("  Seleccione orden: ").strip().lower()
            if sub == "a":
                ordenados = sorted(reemplazantes, key=lambda d: (d["apellido"], d["nombre"]))
                mostrar_docentes(ordenados, "DOCENTES REEMPLAZANTES - Orden Alfabético")
            elif sub == "b":
                ordenados = ordenar_por_antiguedad(reemplazantes, descendente=True)
                mostrar_docentes(ordenados, "DOCENTES REEMPLAZANTES - Mayor a Menor Antigüedad")
            elif sub == "c":
                ordenados = ordenar_por_antiguedad(reemplazantes, descendente=False)
                mostrar_docentes(ordenados, "DOCENTES REEMPLAZANTES - Menor a Mayor Antigüedad")
            else:
                print("  Opción no válida.")

        elif opcion == "6":
            texto = input("  Ingrese apellido o nombre a buscar: ").strip()
            if texto:
                resultados = buscar_docente(todos, texto)
                if resultados:
                    mostrar_docentes(resultados, f"RESULTADOS DE BÚSQUEDA: '{texto}'")
                else:
                    print(f"  No se encontraron docentes con '{texto}'.")
            else:
                print("  Debe ingresar un texto para buscar.")

        elif opcion == "0":
            print("\n  ¡Hasta luego!")
            break

        else:
            print("  Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
