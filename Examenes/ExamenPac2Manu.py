# ---------------------------------------------------
# Generador de Menús Aleatorios - Prueba de Evaluación
# Autor: Alumno/a
# Fecha: --
# ---------------------------------------------------
# Funcionalidades:
# 1. Añadir plato
# 2. Listar platos
# 3. Generar menú aleatorio
# 4. Listar menús generados
# 5. Borrar menú generado
# 6. Salir
# ---------------------------------------------------

# Importación de módulos
import os, random

# Declaración de variables
entrantes = []
principales = []
postres = []
menus = []

# Función menú
def mostrar_menu():
    print("""\n--- GENERADOR DE MENÚS ALEATORIOS ---
        1. Añádir plato
        2. Listar platos
        3. Generar menú aleatorio
        4. Listar menús generados
        5. Borrar menú generado
        6. Salir
    """)

# Programa principal
while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    mostrar_menu()
    try:
        opcion = int(input('Elije una opción: '))
    except ValueError:
        print('⚠️ Error, debes introducir un número del 1 al 6')
        continue

    match opcion:

        case 1:
            # Añadir plato
            nombre = input('Nombre del plato: ').strip()
            tipo = input('Tipo de plato (entrante / principal / postre)').strip().lower()

            if tipo == 'entrante':
                entrantes.append(nombre)
                print(f'✅ Entrante "{nombre}" añadido correctamente')
            elif tipo == 'principal':
                principales.append(nombre)
                print(f'✅ Principal "{nombre}" añadido correctamente')
            elif tipo == 'postre':
                postres.append(nombre)
                print(f'✅ Postre "{nombre}" añadido correctamente')
            else:
                print('⚠️ Tipo de plato no válido. Debe ser "entrante", "principal" o "postre"')
        
        case 2:
            if not any([entrantes, principales, postres]):
                print('📭 No hay platos registrados aún')
            else:
                # Listar los platos en formato tabla
                print(f'\n--- LISTA DE PLATOS ---')

                # Determinar el número máximo de filas según la categoría más larga
                max_filas = max(len(entrantes), len(principales), len(postres))

                # Encabezado de la tabla
                print(f'{"ENTRANTES".ljust(25)}{"PRINCIPALES".ljust(25)}{"POSTRES".ljust(25)}')
                print('-' * 75)

                # Filas de productos
                for i in range(max_filas):
                    e = entrantes[i] if i < len(entrantes) else ''
                    p = principales[i] if i < len(principales) else ''
                    pos = postres[i] if i < len(postres) else ''
                    print(f'{e.ljust(25)}{p.ljust(25)}{pos.ljust(25)}')
        case 3:
            # Generamos menús aleatorios
            if not entrantes or not principales or not postres:
                print('⚠️ Debes tener al menos un plato en cada categoría para generar un menú')
            else:
                menu = (random.choice(entrantes), random.choice(principales), random.choice(postres))
                menus.append(menu)
                print(f'\n🎉 Menú generado: ')
                print(f'Entrante: {menu[0]}, Principal: {menu[1]}, Postre: {menu[2]}')
        case 4:
            # Listar menús generados
            if not menus:
                print('📭 No se han generado menús aún')
            else:
                print('\n--- MENÚS GENERADOS ---')
                print(f'{"Nº".ljust(5)}{"ENTRANTE".ljust(25)}{"PRINCIPAL".ljust(25)}{"POSTRE".ljust(25)}')
                print('-' * 80)
                for i, (e, p, pos) in enumerate(menus, start=1):
                    print(f'{str(i).ljust(5)}{e.ljust(25)}{p.ljust(25)}{pos.ljust(25)}')
        case 5:
            if not menus:
                print('📭 No hay menús para borrar')
            else:
                try:
                    num = int(input(f'Introduce el número del menú a borrar (1-{len(menus)})'))
                    if 1 <= num <= len(menus):
                        eliminado = menus.pop(num-1)
                        print(f'🗑️ Menú {num} eliminado: {eliminado}')
                    else:
                        print('⚠️ Número fuera de rango')
                except ValueError:
                    print('⚠️ Debes introducir un número válido')
        case 6:
            print('👋 Gracias por usar el Generador de Menús. ¡Hasta pronto!')
            break
        case _:
            print('⚠️ Opción no válida. Introduce un número entre 1 y 6')

    input('\nPulse cualquier tecla para continuar...')