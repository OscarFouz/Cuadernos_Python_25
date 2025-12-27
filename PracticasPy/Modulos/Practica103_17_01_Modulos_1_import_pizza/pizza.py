def make_pizza(size, *toppings):
    '''
    Resumen de la pizza enviada a cocina
    '''
    ingredientes = ','.join(f"'{ingrediente}'" for ingrediente in toppings)
    print(f'Haciendo la pizza {size} con los ingredientes: {ingredientes}')


