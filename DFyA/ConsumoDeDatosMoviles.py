print('Consumo de datos moviles')

gb = float(input('Cantidad de GB consumidos: '))
price = float(input('Precio por GB: '))

cost = gb * price

print('El costo por gastar', gb, 'GB es de $' + str(cost))