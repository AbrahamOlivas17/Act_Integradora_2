# Act Integradora 2 - Servicios de Internet

Programa que resuelve los 4 apartados del caso:

1. Cableado optimo de las colonias con fibra optica (arbol de expansion minima).
2. Ruta mas corta que visita cada colonia una vez y regresa al inicio (TSP).
3. Flujo maximo de informacion del nodo inicial al nodo final.
4. Poligonos de influencia de las centrales y central mas cercana.

## Requisitos

- Python 3 (cualquier version reciente)

## Como ejecutar

Opcion 1, pegar los datos directamente en la consola:

```
python Actint2.py
```

Luego se pega toda la entrada y se cierra con `Ctrl + Z` y despues `Enter`.

Opcion 2, con archivo de texto:

```
python Actint2.py < entrada.txt
```

## Formato de la entrada

```
N
matriz N x N de distancias en km
matriz N x N de capacidades de flujo
N pares (x,y) con la ubicacion de las centrales
```

Las matrices se escriben una fila por renglon. Las celdas con 0 significan
que no hay conexion directa (la diagonal principal es 0 en ambas matrices).

## Valores de prueba

Entrada:

```
4

 0 16 45 32
16  0 18 21
45 18  0  7
32 21  7  0

 0 48  12  18
52  0 42 32
18 46  0 56
24 36 52  0

(200,500)
(300,100)
(450,150)
(520,480)
```

Salida esperada:

```
1. Forma de cablear las colonias con fibra:
(C,D)
(A,B)
(B,C)

2. Ruta a seguir por el personal:
A -> B -> C -> D -> A
Distancia total: 73 km

3. Valor de flujo maximo de informacion: 78

4. Lista de poligonos de las centrales:
[(366.9,600.0), (100.0,600.0), (100.0,262.5), (311.5,315.4), (350.8,343.5)]
[(100.0,0.0), (416.7,0.0), (311.5,315.4), (100.0,262.5)]
[(416.7,0.0), (620.0,0.0), (620.0,286.4), (350.8,343.5), (311.5,315.4)]
[(620.0,286.4), (620.0,600.0), (366.9,600.0), (350.8,343.5)]
Central mas cercana a (0,0): (300.0,100.0)
```
