---
notion-id: 2b04387cb6f38056be90f4df3baa9569
---
# Troubleshooting

---

# 1ra Sección; Algoritmos.

---

  

## 1. ¿While o for?

Cuando necesitamos iterar sobre un structure data se usa normalmente el ciclo `for`, sin embargo, hay situaciones donde cambiaremos de herramienta:

- **For (Automático):** Cuando necesitamos que el iterator no cambie su valor durante el recorrido (es decir, que recorra de izquierda a derecha en un solo sentido).
- **While (Manual):** Cuando queremos hacer un recorrido más complejo. Inicializamos la variable `i` nosotros con un 0, e indicamos en cada vuelta lo que queremos que se haga y cómo se comporte nuestro iterator (ej. `i + 1` o `i + 2`).

> El error del que surgió esta duda es porque a la hora de querer recorrer un array con `for` y saltarme algunos iteradores en el camino, el `for` no me permitía cambiar el valor de `i`. Para ello salió `while` al rescate.

## 2. ¿Estoy sumando o acumulando? (+, +=)

Cuando queremos que una variable tenga un nuevo valor añadido por cada vuelta es importante recordar usar el acumulador `+=`. Si solo usamos el sumador, en cada vuelta la variable regresa a su posición original.

- `+=` : Para acumular dentro de una variable.
- `+` o `-` : Para realizar una operación simple.

## 3. Economizando la memoria (Variables generales)

Cuando escribimos código, es mejor pensar en cómo hacer trabajar menos a la computadora. En este problema hablamos de guardar un valor constante para su posterior uso.

Cuando tenemos un valor que se repite, en lugar de hacer evaluar a la memoria eso, mejor hacemos que lo haga una sola vez y lo guarde en un lugar para usarlo después.

```python
n = len(arr)
for i in range(n):
    # código...
```

## 4. Los casos y el embudo (If, elif y else)

Es preferente que cuando analicemos un caso, no usemos siempre los `elif`. Cuando un caso puede ser negro o blanco, mejor usar un `if` y un `else`. Así si algo no debe de estar dentro del input que la función va a recibir, entonces se va directo al `else`.

```python
if condición_especifica:
    # hacer algo
else:
    # todo lo demás que no cumple
```

Esto hace el código más eficiente porque no evalúa múltiples condiciones innecesariamente cuando solo hay dos opciones posibles.

## 5. La trampa del iluso (Constrains)

Esta nota es más bien un recordatorio para aquellos que buscan hacer una entrevista técnica. ¡Los entrevistadores buscarán confundirte, no caigas!

- Usualmente te darán un par de ejercicios donde usarás bloques `for`/`while` para... ¡BAM! después meterte un ejercicio donde los bucles son conflictivos.
- **Presta atención a las constraints**, ahí está la clave.

**Reglas de oro para constraints:**

- Si las constraints te avisan que 1 ≤ n ≤ 100: **Usa bucles** (son pocos datos).
- Si las constraints te avisan que 1 ≤ n ≤ 10^12: **Usa matemáticas** (son un montón de datos).

## 6. La Ana que le gusta las Gramas (Diccionarios)

En programación, es bueno recordar a nuestros amigos los **diccionarios** o **hash maps**, especialmente cuando surgen preguntas como:

> 'Hola juan Que haces' y 'Hola que hace' ¿Puedes armar la misma frase de la segunda con las palabras de la primera?"

Para no quedarnos en blanco, usaremos la lógica del **histograma**:

1. **Crear un diccionario** que contenga cada tipo de letra en la oración y su cantidad.
	- _Ejemplo:_ En la primera oración `"H": 1`.
2. **Comparar con un** `**for**` las letras que necesitamos de la segunda oración y restarlas.
	- _Ejemplo:_ Necesitamos `H: 1` y tenemos `H: 1` → `dic["H"] -= 1`.

**El truco:** Si el `for` no encuentra la letra en la segunda oración o el conteo llega a negativo, sabremos que la pregunta es **falsa** de lo contrario sera **verdadera.**

### Notas para este tema

- Crear el histograma puede sonar difícil, pero no es más que crear un diccionario y usar un `for` para recorrer letra a letra la primera oración y añadirlas al diccionario como llave, con su valor siendo 1 (si es la primera vez). Si ya existe la llave, basta con sumar 1 por cada vuelta.
    
	Esto en código se ve así:
    
	```python
	word = 'brontosaurus'
	d = dict()
	for c in word:
	    if c not in d:
	        d[c] = 1
	    else:
	        d[c] = d[c] + 1
	print(d)
	```
    
	Y el output es este:  
	`\{'b': 1, 'r': 2, 'o': 2, 'n': 1, 't': 1, 's': 2, 'a': 1, 'u': 2\}`
    
	Aunque la manera mas profesional es usar el método _get()_ (https://www.py4e.com/html3/09-dictionaries en la parte “Dictionary as set counters” un poco abajo viene la explicación mas a profundidad), esto hará que el código sea mucho mas limpio y legible, de tal manera que se vería así:
    
	```python
	word = 'brontosaurus'
	d = dict()
	for c in word:
	    d[c] = d.get(c,0) + 1
	print(d)
	```
    
	- También podemos aplicar dicho concepto a los anagramas, por ello el titulo, solo que en lugar de iterar por palabras iteramos por letras.

## 7. Foreando al for (bucles anidados)

Cuando estamos en un array del tipo 2D es importante conocer la herramienta de los **bucles anidados**, ya que esta nos ayudará a navegar como Jimbe de One Piece los mares del array bi-dimensional.

Un bucle anidado funge como tu brújula dentro del array;

- Se compone de un bucle `for` que en su interior tiene otro bucle `for`.
- Las iterables de los respectivos bucles hacen la labor de ser tus dos puntas, una apuntando al norte-sur y la otra al este-oeste.

Justo bajo esa lógica es que podemos recorrer el array haciendo las maromas que queramos, bien puedes seleccionar un iterador para que te pase la lista de arrays mientras que el otro inspecciona lo que contiene cada array dentro de la lista, o bien que uno se dedique a iterar sobre las filas mientras el otro sobre las columnas (que suele ser el caso más usual).

```python
arr = [[1,2,3,4], [1,2,3,4], [1,2,3,4]]

for i in range(len(arr)):
    for j in range(len(arr[i])):
        print(f"Este valor cambia solo cuando el iterador interno termina sus procesos: {i}")
        print(f"Este valor cambia cada vuelta del iterador interno: {j}")
```

**Nota:** En este ejercicio aprendí que para que un iterador tenga solo cierta duración deseada, es más fácil usar el delimitador que la función `range()` de Python ya tiene por defecto, es decir: _(¿dónde empiezo?, ¿dónde termino?, ¿cuántos saltos doy por cada iteración?)_

## 8. Soy solo un explorador 2D para ti? (mas usos de los bucles anidados)

Como vimos anteriormente los **bucles anidados** funcionan bien para navegar en los **array 2D** pero **su uso no se limita a ellos**, los bucles anidados hacen la labor de ser dos manos en una linea de producción, mientras una mano hace una cosa, la otra mano puede hacer otra.

Los bucles for anidados nos pueden ayudar en una caminata a que uno tenga la tarea de mirar al frente supervisando el peligro y mientras que el otro las cuenta las migajas que fuimos dejando.

> **Esto quiere decir que podemos usarlos también en los array lineales,** podemos hacer que mientras uno recorra la linea, el otro supervise la cantidad de slots abarcados.

```python
arr = [4,2,1,3]
timesMoved = 0

 for i in range(len(arr)):
        chaos = (arr[i] - 1) - i
        if chaos > 2:
            print("Too chaotic")
            return
        
        else:
            for j in range(max(0,arr[i] - 2), i):
                if arr[j] > arr[i]:
                    timesMoved += 1        
 
    print(timesMoved)
```

**Nota:** Este ejercicio fue un dolor de cabeza, recién me habían cambiado la medicación dándome niebla mental, mi confianza estaba el tope porque ya resolvía ejercicios easy en hackerank y me sentía invencible, pero llego este ejercicio a darme un BONK gigantesco en la cabeza y hacerme replantear como se resolvían estos. Finalmente y con un poco de ayuda (mi gran code reviewer, Gemini) pude resolverlo y conseguí abrirme paso a un nuevo tipo de ejercicio. Aplausos Yael, los estas haciendo bien, de mi para ti.

## 9. A lo max-steel (función max)

Entre las muchas built-in functions que python tiene incluido existe una que su función nos ahorrara mucho trabajo, esta se llama _max()_ y su función es la de iterar entre dos valores y regresar el mas grande de los dos, este es util cuando queremos usar un tope versátil. ej;

  

```python
max(0,5)
```

El output seria `5`

## 10. Otra trampa, otro iluso (constrains II)

Si bien anteriormente mencionaba que a veces los bucles en ejercicios con inputs gigantescos podían ser problemáticos, la realidad es que no por ello los debes descartar al ver un **constrain** del tipo 1≤n≤10^5. Al contrario, pueden ser tus mejores aliados, solo recuerda que debes optimizar al máximo cuando veas estos.

## 11. La pizza se come por rebanadas (slicing)

Cuando tenemos una `lista` en python, podemos maniobrar con ella de distintas maneras, pero una de las mas interesantes es que

> Podemos robar solo cierta cantidad de items a nuestra conveniencia, a eso se le llama **slicing**.

Como algoritmo es en esencia copiar desde donde tu quieras que comience hasta donde quieras que termine, los items del array en un nuevo array. Pero la buena noticia es que no modifica la lista original, solo copia dichos items a la memoria! Es como si tuviéramos una pizza y tomáramos solo los pedazos que queremos comer y lo demás lo dejamos para no ser avaros.

En python se ve así:

```python
pizza = [1,2,3,4,5,6,7,8,]
rebanada = pizza[0:2]
print(rebanada)
```

  
Esto oficialmente parte ese pedazo de pizza para ti solo y da como output:

`[1,2]`

**Nota:** Recordar que **el slicing tiene tres parámetros** _**(inicio, fin, saltos)**,_ siendo la parte de saltos, la cantidad de indices a recorrer en cada iteration (el truco más famoso de entrevista es usar un salto negativo `[::-1]`. Eso invierte la lista completa (lee la pizza al revés). Ademas debemos recordar que el fin es un < (menor que), así que no considerara al final como su indice a tomar.

**Nota** sobre la función _`del()`:_ esta nos permite **borrar** de la lista original los pedazos que elegimos. OJO!! **borra** los elementos de la lista original

## 12. Memorizando nuestra memoria. (Big O notation)

En el software es indispensable optimizar nuestros scripts, la memoria es un recurso valioso y escaso, mi error de novato ha sido crear algoritmos que con pocos datos va bien, pero con una cantidad de datos mas grande suele flaquear en optimizacion.

> Ahí es donde debemos hacer uso de nuestra **Big O notation.**

Sirve para medir si nuestro algoritmo es increíble o, funciona… que es lo importante

Por ello vamos a realizar un repaso breve para tener la información a la mano:

- O(**1**): El algoritmo tarda exactamente lo mismo en conseguir la información desde cualquier parte del data pack. (Es rápido y eficiente)
- O(**log n**): Tarda un poco menos que la cantidad de datos que el algoritmo contiene, en encontrar un dato en especifico. (De los mejorcitos)
- O(**n**): Tarda lo mismo en recorrer los datos que su tamaño propio. (Meh, entramos en terreno de “funciona que es lo importante”)
- O(**n log n**): Este algoritmo tarda un poco **mas** de su tamaño propio en obtener un item de su lista. (Sep, terreno meh en todo su esplendor)
- O(n2): Este algoritmo tarda **el cuadrado de su tamano** en conseguir un item de la lista. (Si estas creando uno de estos, en verdad urge una optimizada o crear un código mas decente).
- O(2n): Para encontrar un solo item, tardara 2 a la potencia de la longitud del algoritmo. (Necesitas que te diga algo? Yo creo que lo entiendes sólito)
- O(**n!**): Nmms conseguir uno de estos debe ser igual de difícil que uno O(1), es terrible optimizacion, Linus Torvald se retuerce por cada algoritmo de este tipo que tu escribes.

Y como se que tipo es mi codigo? Facil:

- **Loops Anidados (Uno DENTRO de otro) = Multiplica ✖️**
	- `for` dentro de `for` = n×n=O(n2). (Peligro).
- **Loops Secuenciales (Uno DESPUÉS de otro) = Suma ➕**
	- Un `for` para limpiar datos, y luego _otro_ `for` separado para imprimirlos.
	- n+n=2n. En Big O, ignoramos las constantes, así que sigue siendo **O(n)**.

# 2da Sección; OOP.

---

  

## 1. La encapsulación y el `getattr`

El problema surge al usar `setattr`. Como Python cambió el nombre original, `setattr` crea una variable nueva con el nombre sin cambiar, generando dos atributos diferentes.

- Al usar la encapsulación, el método de dos guiones bajos da problemas con la función `getattr`.
- **¿Por qué?** El encapsulamiento protege a los atributos, esto da paso a una confusión al usar `getattr(self, key, __AtributoEncapsulado)`, ya que el atributo dentro de la función no será el mismo que el default, sino más bien será uno nuevo creado internamente por Python.
- Cuando intentes cambiar por medio de este método, te creará otro y no cambiará el que querías.

**Solución:** Usa la función `dir()`, esto nos dará un mapeo de todos los atributos (entre otras cosas) y podrás observar cualquier atributo fantasma.

## 2. La memoria sigue importando (Optimizacion de memoria en OOP)

Cuando cambiamos a este nuevo paradigma podemos cometer errores de optimizacion básicos, esto debido a que ignoramos gran parte de los procesos que python realiza en segundo plano, para ello, esta sección es para casos típicos donde podemos olvidar como optimizar la memoria:

- Un valor fijo en el init = 💀: Recordemos que el `__init__` (y sobre todo el `__new__`) crea nuevas estancias cuando se le llama, lo que ocupa memoria, y posterior a eso, el `__init__` construye sus valores en la instancia.
    
	> Si tienes un valor fijo dentro del constructor 💀, es estar usando de forma ineficiente la memoria, y peor aun, **para un solo valor. s**
    
	En su defecto es mejor idea dejar los valores constantes fuera del constructor y los valores dinámicos dentro del constructor.
    

## 3. Querido hijo… mantenme. (Clases abstractas y herencia)

Al usar la librería ABC de python, no abre la posibilidad de crear clases que no son posibles de ser ejecutadas para crear objetos, pero si como un molde de otras clases donde las obligas a tener ciertas funciones.

El uso de este tipo de librerías y sus funciones es el de crear código que haga **únicamente** de molde, mientras sus herederos (clases hijas) solo necesitan tener ese algo que la clase padre mas genérica no tiene.

Bien podríamos decir que el padre entrega métodos pre-fabricados y los hijos se especializan con esos métodos en lo que quieren. Para hacer uso de esto, crearemos la clase padre heredada de la clase ABC

```python
from abc import ABC, abstracmethod

class fathermold(ABC):
		
		@property # Para tratar la funcion como variable
		@abstractmethod # Para indicar, hijo, esto lo haces tu a mi me da hueva
		def FuncionIndispensable(self):
			pass
```

De esta manera, cuando una clase hija quiera la herencia de su papa, python hará de albacea para que el hijo cumpla el testamento del padre (@abstract-method) y posteriormente pueda hacer uso de sus métodos.

Nota: Cuando el hijo tenga que cumplir con el método abstracto, no tiene que ser una función específicamente, con tener el nombre de la variable como el del método seleccionado sera mas que suficiente para el error (que su contenido sirva para lo tu quieres es otra cosa).