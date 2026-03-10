print('Pago semanal con horas extra')

hours = float(input('Ingrese la horas trabajadas: '))
payment = float(input('Ingrese el valor de pago por hora: '))

total = hours * payment

print('Las horas extra pagarán $' + str(total))