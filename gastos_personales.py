def decimal(mensaje, cero=True):
    while True:
        try:
            valor = float(input(mensaje))
            if valor != valor or valor in (float('inf'), float('-inf')):
                print('Ingrese un numero valido.')
            elif valor < 0 or (not cero and valor == 0):
                print('El valor debe ser positivo' + (' o cero.' if cero else '.'))
            else:
                return valor
        except ValueError:
            print('Ingrese un numero valido.')


def entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            print('Ingrese un entero mayor que cero.')
        except ValueError:
            print('Ingrese un numero entero.')


def mostrar_resumen():
    print('\n===== RESUMEN GENERAL =====')
    print(f'Gasto total: ₡{gasto_total:.2f}')
    print(f'Presupuesto restante: ₡{restante:.2f}')
    print(f'Presupuesto utilizado: {porcentaje:.2f}%')
    print(f'Promedio diario: ₡{promedio:.2f}')
    print('\nTotales por dia:')
    for i, total in enumerate(totales_dias, 1):
        print(f'Dia {i}: ₡{total:.2f}')
    print('\nTotales por categoria:')
    for nombre, total in zip(categorias, totales_categorias):
        print(f'{nombre}: ₡{total:.2f}')
    if gasto_total > presupuesto:
        print('\nALERTA: El presupuesto fue superado.')
    else:
        print('\nEl presupuesto no fue superado.')
    max_dia = max(totales_dias)
    min_dia = min(totales_dias)
    print(f'Dia con mayor gasto: {totales_dias.index(max_dia) + 1} (₡{max_dia:.2f})')
    print(f'Dia con menor gasto: {totales_dias.index(min_dia) + 1} (₡{min_dia:.2f})')
    print(f'Categoria con mayor gasto: {categorias[totales_categorias.index(max(totales_categorias))]}')
    print(f'Categoria con menor gasto: {categorias[totales_categorias.index(min(totales_categorias))]}')
    print(f'Dias con gasto superior al promedio: {sum(1 for x in totales_dias if x > promedio)}')
    print(f'Dias sin gastos: {sum(1 for x in totales_dias if x == 0)}')
    if gasto_total == 0:
        print('No hay gastos, por lo que no se calcula el porcentaje por categoria.')
    else:
        altas = [categorias[i] for i, x in enumerate(totales_categorias) if x / gasto_total > 0.40]
        if altas:
            print('Categorias que superan el 40% del gasto total: ' + ', '.join(altas))
        else:
            print('Ninguna categoria supera el 40% del gasto total.')


print('===== SISTEMA DE CONTROL DE GASTOS =====')
presupuesto = decimal('Ingrese el presupuesto disponible: ', False)
dias = entero_positivo('Ingrese la cantidad de dias: ')
cantidad_categorias = entero_positivo('Ingrese la cantidad de categorias: ')
categorias = []
for i in range(cantidad_categorias):
    while True:
        nombre = input(f'Nombre de la categoria {i + 1}: ').strip()
        if nombre:
            categorias.append(nombre)
            break
        print('El nombre no puede estar vacio.')

# Registrar cada dia en una fila y cada categoria en una columna.
matriz_gastos = []
for dia in range(dias):
    print(f'\nDIA {dia + 1}')
    fila = []
    for categoria in categorias:
        fila.append(decimal(f'Ingrese el gasto en {categoria}: '))
    matriz_gastos.append(fila)

# Realizar los calculos sobre los valores ingresados.
totales_dias = [sum(fila) for fila in matriz_gastos]
totales_categorias = []
for columna in range(cantidad_categorias):
    acumulador = 0
    for fila in matriz_gastos:
        acumulador += fila[columna]
    totales_categorias.append(acumulador)
gasto_total = sum(totales_dias)
restante = presupuesto - gasto_total
porcentaje = gasto_total / presupuesto * 100
promedio = gasto_total / dias

# Menu repetitivo con consultas y validacion de opciones.
while True:
    print('\n===== MENU DE CONSULTAS =====')
    print('1. Consultar gastos de un dia')
    print('2. Consultar gastos de una categoria')
    print('3. Mostrar resumen completo')
    print('4. Salir')
    opcion = input('Seleccione una opcion (1-4): ').strip()
    if opcion == '1':
        dia_consulta = entero_positivo('Numero de dia: ')
        if dia_consulta > dias:
            print(f'Error: el dia debe estar entre 1 y {dias}.')
        else:
            print(f'\nGastos del dia {dia_consulta}:')
            for j, nombre in enumerate(categorias):
                print(f'{nombre}: ₡{matriz_gastos[dia_consulta - 1][j]:.2f}')
            print(f'Total: ₡{totales_dias[dia_consulta - 1]:.2f}')
    elif opcion == '2':
        print('\nCategorias disponibles:')
        for i, nombre in enumerate(categorias, 1):
            print(f'{i}. {nombre}')
        indice = entero_positivo('Numero de categoria: ')
        if indice > cantidad_categorias:
            print(f'Error: la categoria debe estar entre 1 y {cantidad_categorias}.')
        else:
            print(f'\nGastos en {categorias[indice - 1]}:')
            for i in range(dias):
                print(f'Dia {i + 1}: ₡{matriz_gastos[i][indice - 1]:.2f}')
            print(f'Total: ₡{totales_categorias[indice - 1]:.2f}')
    elif opcion == '3':
        mostrar_resumen()
    elif opcion == '4':
        print('Gracias por utilizar el sistema. Hasta pronto.')
        break
    else:
        print('Opcion inexistente. Seleccione de 1 a 4.')

