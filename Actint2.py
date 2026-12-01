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
        
    # Leer coordenadas de las centrales (todas las lineas que queden)
    centrales = []
    while idx < len(lineas):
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

# 4. CENTRAL MAS CERCANA Y POLIGONOS (Voronoi por recorte de poligonos)
def recortar_medio_plano(poly, a, b, c):
    # Conserva los puntos donde a*x + b*y <= c
    if not poly:
        return []
    resultado = []
    n = len(poly)
    for i in range(n):
        p = poly[i]
        q = poly[(i + 1) % n]
        fp = a * p[0] + b * p[1] - c
        fq = a * q[0] + b * q[1] - c
        if fp <= 0:
            resultado.append(p)
        if (fp < 0 and fq > 0) or (fp > 0 and fq < 0):
            t = fp / (fp - fq)
            resultado.append((p[0] + t * (q[0] - p[0]),
                              p[1] + t * (q[1] - p[1])))
    return resultado

def resolver_centrales(centrales):
    if not centrales:
        return []
    xs = [c[0] for c in centrales]
    ys = [c[1] for c in centrales]
    margen = 100.0
    caja = [(min(xs) - margen, min(ys) - margen),
            (max(xs) + margen, min(ys) - margen),
            (max(xs) + margen, max(ys) + margen),
            (min(xs) - margen, max(ys) + margen)]

    poligonos = []
    for i, ci in enumerate(centrales):
        poly = caja
        for j, cj in enumerate(centrales):
            if i == j or ci == cj:
                continue
            # Puntos mas cercanos a ci que a cj
            a = 2 * (cj[0] - ci[0])
            b = 2 * (cj[1] - ci[1])
            c = cj[0] ** 2 + cj[1] ** 2 - ci[0] ** 2 - ci[1] ** 2
            poly = recortar_medio_plano(poly, a, b, c)
            if not poly:
                break
        if poly:
            poligonos.append([(round(x, 1), round(y, 1)) for x, y in poly])
    return poligonos

def central_mas_cercana(x, y, centrales):
    # Devuelve la central con menor distancia euclidiana al punto
    mejor = centrales[0]
    mejor_d = (x - mejor[0]) ** 2 + (y - mejor[1]) ** 2
    for c in centrales[1:]:
        d = (x - c[0]) ** 2 + (y - c[1]) ** 2
        if d < mejor_d:
            mejor_d = d
            mejor = c
    return mejor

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
    poligonos = resolver_centrales(centrales)
    print("\n4. Lista de poligonos de las centrales:")
    for poly in poligonos:
        poly_str = ", ".join([f"({x},{y})" for x, y in poly])
        print(f"[{poly_str}]")
    if centrales:
        cerca = central_mas_cercana(0, 0, centrales)
        print(f"Central mas cercana a (0,0): ({cerca[0]},{cerca[1]})")

if __name__ == "__main__":
    main()