import streamlit as st

st.title("Prog48_11")

st.markdown("""### Hecho por:
- Aldo Gael Durán Martínez
- José Santiago Guerrero
- Sebastián Alejandro Guerrero
- Angel Yahel López Zepeda""")

st.divider()

st.markdown("""# ProgramaciónATS: Programa 30
# Diccionarios en Python

En esta explicación, Alejandro introduce el uso de los diccionarios en Python. Un diccionario es una colección de datos que funciona mediante pares `clave: valor`. Esto significa que cada elemento tiene una clave que sirve para identificarlo y un valor asociado a esa clave. Además, las claves no pueden repetirse dentro del mismo diccionario.

## Inicialización de un diccionario

Para comenzar, Alejandro explica que se puede crear un diccionario vacío utilizando llaves `{}`. Esto sirve cuando todavía no se tienen datos, pero se quiere preparar la estructura para agregar elementos después.

```python
diccionario = {}

print(diccionario)
```

Al ejecutar este código, se muestra en pantalla un diccionario vacío:

```python
{}
```

## Definición de una traducción de colores

Después, Alejandro muestra cómo llenar un diccionario con información. En este ejemplo, las claves son colores escritos en español y los valores son sus traducciones al inglés. También explica la diferencia entre un diccionario y un set, ya que en un set solo se guarda un elemento, mientras que en un diccionario cada elemento está formado por una clave y un valor.

```python
diccionario = {
    'azul': 'blue',
    'rojo': 'red',
    'verde': 'gris'
}

print(diccionario)
```

Con este código se imprime todo el diccionario, mostrando cada color junto con su traducción correspondiente.

## Acceso a valores específicos

Luego, Alejandro explica que no siempre es necesario imprimir todo el diccionario. Si solo se quiere obtener un valor específico, se debe escribir el nombre del diccionario y colocar la clave entre corchetes.

```python
diccionario = {
    'azul': 'blue',
    'rojo': 'red',
    'verde': 'gris'
}

print(diccionario['azul'])
```

En este caso, como se está accediendo a la clave `'azul'`, el resultado será:

```python
blue
```

## Agregar y modificar elementos

Más adelante, Alejandro aclara que los diccionarios son estructuras desordenadas, aunque al imprimirlos puedan parecer ordenados. También muestra que la misma sintaxis sirve tanto para agregar un nuevo elemento como para modificar uno que ya existe.

Para agregar un nuevo elemento, se escribe una nueva clave y se le asigna un valor:

```python
diccionario['amarillo'] = 'yellow'
```

Para modificar un valor existente, se utiliza una clave que ya estaba en el diccionario y se le asigna un nuevo valor:

```python
diccionario['azul'] = 'BLUE'
```

El código completo quedaría así:

```python
diccionario = {
    'azul': 'blue',
    'rojo': 'red',
    'verde': 'gris'
}

diccionario['amarillo'] = 'yellow'
diccionario['azul'] = 'BLUE'

print(diccionario)
```

Al imprimir el diccionario, se puede observar que se agregó la clave `'amarillo'` y que el valor de la clave `'azul'` fue cambiado.

## Eliminación de elementos

Después, Alejandro introduce la instrucción `del`, que sirve para eliminar una clave junto con el valor que tiene asociado dentro del diccionario.

```python
diccionario = {
    'azul': 'BLUE',
    'rojo': 'red',
    'verde': 'gris',
    'amarillo': 'yellow'
}

del diccionario['verde']

print(diccionario)
```

En este ejemplo, se elimina la clave `'verde'`, por lo que también desaparece su valor correspondiente.

## Estructuras anidadas: agenda

Finalmente, Alejandro muestra que los diccionarios pueden guardar datos más complejos. Sus valores no tienen que ser solamente textos o números, también pueden ser listas, tuplas u otros diccionarios.

Primero, crea una agenda donde la clave es el nombre de una persona y el valor es una lista con su edad y estatura.

```python
diccionario = {
    'alejandro': [22, 1.73]
}

print(diccionario['alejandro'])
```

Al acceder a la clave `'alejandro'`, se imprime la lista completa con sus datos.

Después, modifica la estructura para que el valor ya no sea una lista, sino otro diccionario. Esto permite organizar mejor la información, porque cada dato tiene su propia clave interna.

```python
diccionario = {
    'alejandro': {
        'edad': 22,
        'estatura': 1.73
    }
}

print(diccionario['alejandro'])
```

Con esta estructura anidada, la información queda más clara y fácil de entender, ya que en lugar de depender del orden de una lista, se puede acceder a los datos mediante claves descriptivas como `'edad'` o `'estatura'`.""")