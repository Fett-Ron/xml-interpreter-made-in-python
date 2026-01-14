from itertools import product
import time

# Evalúa si el contenido de un paquete es válido
def is_container_valid(container, V_max, P_max):
    total_volumen = sum(p["volumen"] for p in container)
    total_peso = sum(p["peso"] for p in container)
    return total_volumen <= V_max and total_peso <= P_max

# Generar todas las asignaciones posibles de paquetes a contenedores
def brute_force_bin_packing(paquetes, V_max, P_max, C_container):
    n = len(paquetes)
    best_solution = None
    best_cost = C_container * n
    
    # Product da una lista de enteros donde cada numero representa el contenedor, y el
    # indice del contenedor es el paquete que contendrá
    # Ejemplo, para la lista (0, 1 ,0) el paquete 0 y 2 van al contenedor 0, y el paquete
    # 1 va al contenedor 1
    # Itera todas esas combinaciones posibles
    for combination in product(range(n), repeat=n):
        # Construir los contenedores según la asignación actual
        containers = [[] for _ in range(n)]
        # print(combination)
        # Asigna los paquetes a los contenedores según lo descrito anteriormente
        for i, container_index in enumerate(combination):
            containers[container_index].append(paquetes[i])
        
        # Filtrar contenedores vacíos
        containers = [c for c in containers if c]
        
        # Validar si todos los contenedores cumplen las restricciones
        if all(is_container_valid(c, V_max, P_max) for c in containers):
            cost = len(containers) * C_container
            if cost < best_cost:
                best_cost = cost
                best_solution = containers
    
    return best_solution, best_cost

paquetes = []
opcion = input("presione\n1. para la version corta\ncualquier boton para la version larga: ")
# Datos del problema
if opcion == "1": # version corta
    paquetes = [
        {"id": 1, "volumen": 5, "peso": 2}, {"id": 2, "volumen": 4, "peso": 3},
        {"id": 3, "volumen": 3, "peso": 4}, {"id": 4, "volumen": 2, "peso": 1},
        {"id": 5, "volumen": 6, "peso": 3}, {"id": 6, "volumen": 4, "peso": 2},
        {"id": 7, "volumen": 4, "peso": 2}
    ]
else: # version grande
    paquetes = [
        {"id": 1, "volumen": 5, "peso": 2}, {"id": 2, "volumen": 4, "peso": 3},
        {"id": 3, "volumen": 3, "peso": 4}, {"id": 4, "volumen": 2, "peso": 1},
        {"id": 5, "volumen": 6, "peso": 3}, {"id": 6, "volumen": 4, "peso": 2},
        {"id": 7, "volumen": 3, "peso": 3}, {"id": 8, "volumen": 5, "peso": 5},
        {"id": 9, "volumen": 2, "peso": 2}, {"id": 10, "volumen": 4, "peso": 4},
        {"id": 11, "volumen": 7, "peso": 3}, {"id": 12, "volumen": 3, "peso": 2},
        {"id": 13, "volumen": 1, "peso": 1}, {"id": 14, "volumen": 2, "peso": 1},
        {"id": 15, "volumen": 5, "peso": 6}, {"id": 16, "volumen": 3, "peso": 3},
        {"id": 17, "volumen": 6, "peso": 4}, {"id": 18, "volumen": 2, "peso": 2},
        {"id": 19, "volumen": 4, "peso": 5}, {"id": 20, "volumen": 3, "peso": 1},
        {"id": 21, "volumen": 5, "peso": 3}, {"id": 22, "volumen": 6, "peso": 2},
        {"id": 23, "volumen": 3, "peso": 4}, {"id": 24, "volumen": 1, "peso": 1},
        {"id": 25, "volumen": 4, "peso": 2}
    ]

V_max = 12  # Capacidad de volumen del contenedor
P_max = 9   # Capacidad de peso del contenedor
C_container = 50  # Costo por contenedor

# Ejecutar fuerza bruta
start_time = time.time()
solution, cost = brute_force_bin_packing(paquetes, V_max, P_max, C_container)
end_time = time.time()
for i in range(len(solution)):
    print("contenedor ", i, ": ", solution[i])
print("costo: ", cost)
elapsed_time = end_time - start_time
print(f"Tiempo transcurrido: {elapsed_time:.6f} segundos")