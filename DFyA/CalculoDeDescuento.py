print('Cálculo de descuento')

productPrice = float(input('Precio de un producto: $'))
discount = float(input('Descuento en el producto: %'))

finalPrice = productPrice - (productPrice * (discount/100))

print('El precio final del producto es: $' + str(finalPrice))