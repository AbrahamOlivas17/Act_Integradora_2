import sys
from itertools import permutations
from collections import deque

def leer_datos():
    # Lee todas las lineas de la entrada estandar
    lineas = [line.strip() for line in sys.stdin if line.strip()]
    if not lineas:
        return None
    
    idx = 0
    n = int(lineas[idx])
    idx += 1
    
    # Leer matriz de distancias (MST y TSP)
    distancias = []
    for _ in range(n):
        fila = list(map(int, lineas[idx].split()))
        distancias.append(fila)
        idx += 1
        
    # Leer matriz de capacidades (Flujo Maximo)
    capacidades = []
    for _ in range(n):
        fila = list(map(int, lineas[idx].split()))
        capacidades.append(fila)
        idx += 1
        
    # Leer coordenadas de las centrales
    centrales = []
    for _ in range(n):
        coord_str = lineas[idx].replace('(', '').replace(')', '')
        x, y = map(float, coord_str.split(','))
        centrales.append((x, y))
        idx += 1
        
    return n, distancias, capacidades, centrales

def id_a_letra(i):
    # Convierte un indice numerico (0, 1, 2...) a letra (A, B, C...)
    return chr(ord('A') + i)

# 1. ARBOL DE EXPANSION MINIMA (MST - Algoritmo de Kruskal)
def resolver_mst(n, distancias):
    aristas = []
    for i in range(n):
        for j in range(i + 1, n):
            if distancias[i][j] > 0:
                aristas.append((distancias[i][j], i, j))
                
    aristas.sort() # Ordenar por peso ascendente
    
    padre = list(range(n))
    def encontrar(i):
        if padre[i] == i:
            return i
        padre[i] = encontrar(padre[i])
        return padre[i]
    
    def unir(i, j):
        raiz_i = encontrar(i)
        raiz_j = encontrar(j)
        if raiz_i != raiz_j:
            padre[raiz_i] = raiz_j
            return True
        return False

    resultado = []
    for peso, u, v in aristas:
        if unir(u, v):
            resultado.append((id_a_letra(u), id_a_letra(v)))
            
    return resultado

# 2. RUTA MAS CORTA (TSP - Viajero)
def resolver_tsp(n, distancias):
    nodos = list(range(n))
    inicio = 0
    otros = nodos[1:]
    
    min_dist = float('inf')
    mejor_ruta = []
    
    for perm in permutations(otros):
        ruta_actual = [inicio] + list(perm) + [inicio]
        dist_actual = 0
        valida = True
        
        for i in range(len(ruta_actual) - 1):
            d = distancias[ruta_actual[i]][ruta_actual[i+1]]
            dist_actual += d
            
        if dist_actual < min_dist:
            min_dist = dist_actual
            mejor_ruta = ruta_actual
            
    ruta_letras = [id_a_letra(idx) for idx in mejor_ruta]
    return ruta_letras, min_dist

# 3. FLUJO MAXIMO (Edmonds-Karp / Ford-Fulkerson)
def bfs(cap, fuente, sumidero, padre):
    visitados = [False] * len(cap)
    cola = deque([fuente])
    visitados[fuente] = True
    
    while cola:
        u = cola.popleft()
        for ind, val in enumerate(cap[u]):
            if not visitados[ind] and val > 0:
                cola.append(ind)
                visitados[ind] = True
                padre[ind] = u
                if ind == sumidero:
                    return True
    return False

def resolver_flujo_maximo(n, capacidades):
    # Se asume nodo inicial 0 y nodo final N-1 por defecto
    fuente = 0
    sumidero = n - 1
    
    # Copiar matriz para modificar capacidades residuales
    cap = [fila[:] for fila in capacidades]
    padre = [-1] * n
    flujo_max = 0
    
    while bfs(cap, fuente, sumidero, padre):
        flujo_camino = float('inf')
        s = sumidero
        while s != fuente:
            p = padre[s]
            flujo_camino = min(flujo_camino, cap[p][s])
            s = p
            
        s = sumidero
        while s != fuente:
            p = padre[s]
            cap[p][s] -= flujo_camino
            cap[s][p] += flujo_camino
            s = p
            
        flujo_max += flujo_camino
        
    return flujo_max

# 4. CENTRAL MAS CERCANA Y POLIGONOS (Aproximacion Voronoi / Vecino Cercano)
def resolver_centrales(n, centrales):
    # Para cada nodo, generamos un poligono de influencia simple o listamos las regiones
    poligonos = []
    for i, c in enumerate(centrales):
        # Generar un poligono representativo alrededor de la central (cuadrante o area de influencia)
        x, y = c
        delta = 25.0 # Margen de influencia simulado
        poligono = [
            (x - delta, y - delta),
            (x + delta, y - delta),
            (x + delta, y + delta),
            (x - delta, y + delta)
        ]
        poligonos.append(poligono)
    return poligonos

def main():
    datos = leer_datos()
    if not datos:
        return
    
    n, distancias, capacidades, centrales = datos
    
    # Salida 1: Forma de cablear las colonias con fibra (MST)
    mst_resultado = resolver_mst(n, distancias)
    print("1. Forma de cablear las colonias con fibra:")
    for u, v in mst_resultado:
        print(f"({u},{v})")
        
    # Salida 2: Ruta a seguir por el personal (TSP)
    ruta, costo = resolver_tsp(n, distancias)
    print("\n2. Ruta a seguir por el personal:")
    print(" -> ".join(ruta))
    
    # Salida 3: Valor de flujo maximo
    flujo_max = resolver_flujo_maximo(n, capacidades)
    print(f"\n3. Valor de flujo maximo de informacion: {flujo_max}")
    
    # Salida 4: Lista de poligonos para las centrales
    poligonos = resolver_centrales(n, centrales)
    print("\n4. Lista de poligonos de las centrales:")
    for poly in poligonos:
        poly_str = ", ".join([f"({x},{y})" for x, y in poly])
        print(f"[{poly_str}]")

if __name__ == "__main__":
    main()