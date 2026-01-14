import time
def next_fit(paquetes, V_max, P_max, C_container):
    # Lista para almacenar los contenedores
    containers = [[]]
    
    for paquete in paquetes:
        # Verificar si el paquete cabe en el contenedor actualmente abierto
        current_container = containers[-1]
        total_volumen = sum(p["volumen"] for p in current_container) + paquete["volumen"]
        total_peso = sum(p["peso"] for p in current_container) + paquete["peso"]
        
        if total_volumen <= V_max and total_peso <= P_max:
            # Si cabe, añadir el paquete al contenedor actual
            current_container.append(paquete)
        else:
            # Si no cabe, abrir un nuevo contenedor y añadir el paquete
            containers.append([paquete])
    
    # Calcular el costo total
    total_cost = len(containers) * C_container
    return containers, total_cost

# Datos del problema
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

# Resolver el problema con la heurística Next Fit
start_time = time.time()
solution, cost = next_fit(paquetes, V_max, P_max, C_container)
end_time = time.time()
for i in range(len(solution)):
    print("contenedor ", i, ":")
    for j in range(len(solution[i])):
        print(solution[i][j])
print("costo: ", cost)
elapsed_time = end_time - start_time
print(f"Tiempo transcurrido: {elapsed_time:.8f} segundos")