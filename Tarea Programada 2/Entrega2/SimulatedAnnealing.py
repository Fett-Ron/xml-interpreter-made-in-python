import random
import math
import time

def random_initial_solution(paquetes):
    containers = [None] * 25
    for paquete in paquetes:
        i = random.randint(0, 24)
        if(containers[i] == None): 
            containers[i] = [paquete]
        else:
            containers[i].append(paquete)
    clean_containers = []
    for c in containers:
        if c != None:
            clean_containers.append(c)

    return clean_containers  

    #calcula el costo
def calculate_cost(solution, cost):
    return len(solution) * cost

def check_solution(solution, max_vol, max_weight):
    for container in solution:
        current_vol = sum(paquete["volumen"] for paquete in container)
        current_weight = sum(paquete["peso"] for paquete in container)
        if current_vol > max_vol or current_weight > max_weight:
            return False
    return True


def generate_neighbor(solution):
    #copiar la solucion sin hacer una copia que simplemente apunte
    #al mismo espacio en memoria
    neighbor = [list(container) for container in solution] 
    #elegir un contenedor random
    container_a = neighbor[random.randint(0, len(neighbor) - 1)]
    if container_a == None:
        print("Error, empty container")
        return neighbor
    
    #elegir un paquete random del contenedor elegido
    paquete = container_a.pop(random.randint(0, len(container_a)-1))
    if len(container_a) == 0:  
        #eliminar el contenedor si quedo vacio
        neighbor.remove(container_a)

    #elegir un contenedor random 
    if(len(neighbor) > 0):
        container_b = neighbor[random.randint(0, len(neighbor) - 1)]
    else:
        container_b = []

    if len(container_b) == 0:
        neighbor.append(container_b)
    container_b.append(paquete)
    return neighbor

def simulated_annealing(paquetes, max_vol, max_weight, cont_cost, temp_end, reduce_temp, max_iter):
    current_solution = random_initial_solution(paquetes)
    while (not check_solution(current_solution, max_vol, max_weight)):  
        current_solution = random_initial_solution(paquetes)

    current_cost = calculate_cost(current_solution, cont_cost)
    best_solution = current_solution
    best_cost = current_cost
    temp = current_cost * 0.8 #temperatura inicial es en base a primer costo

    #comenzar enfriamiento
    while temp > temp_end:
        for i in range(max_iter):
            neighbor = generate_neighbor(current_solution)
            if (not check_solution(neighbor, max_vol, max_weight)):
                continue
            neighbor_cost = calculate_cost(neighbor, cont_cost)
            cost_diff = neighbor_cost - current_cost

            #aceptar si neigbor es mayor o si producimos un random menor a 
            #e^(c-n/temp)
            if cost_diff < 0 or random.random() < math.exp(-cost_diff / temp):
                current_solution = neighbor
                current_cost = neighbor_cost

                #revisar costo y actualizar mejor solucion
                if current_cost < best_cost:
                    best_solution = current_solution
                    best_cost = current_cost

        temp *= reduce_temp
    
    return (best_solution, best_cost) 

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

#settear parametros para simulacion
temp_final = 1    
reduce_temp = 0.5   
max_iter = 100 

start_time = time.time()
sol = simulated_annealing(paquetes, 12, 9, 50, temp_final, reduce_temp, max_iter)
end_time = time.time()

print("Solución Simulated Annealing:")
for i, container in enumerate(sol[0], 1):
    print(f"contenedor {i}: {container}")
print(f"costo total: ${sol[1]}")

elapsed_time = end_time - start_time
print(f"Tiempo transcurrido: {elapsed_time:.8f} segundos")