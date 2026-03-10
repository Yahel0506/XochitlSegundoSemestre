print('Conversión de pesos a dólares')

mxn = float(input('Pesos mexicanos: '))
TIPO_DE_CAMBIO = 17.67

usd = mxn/TIPO_DE_CAMBIO

print('La conversión es: $' + str(usd))

