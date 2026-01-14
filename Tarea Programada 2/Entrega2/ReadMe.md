Este proyecto incluye 3 archivos .py con implementaciones para resolver un problema del tipo NP-Duro que es una variación del clásico problema del bin packing.

Para correr la solución al problema de fuerza bruta, usar el comando 
```python3 FuerzaBruta.py```
Donde tendrá la opción de correr la versión corta que consiste en guardar 7 paquetes, o la versión larga que consiste en guardar 25 paquetes. 

La versión de 7 paquetes termina en unos 2-3 segundos. La versión larga corre por un tiempo muy largo (no hemos logrado que termine).

Para correr la solución heurística al problema usando el algoritmo next fit, usar el comando 
```python3 NextFit.py```
Con este comando, se correrá automáticamente la versión larga (25 paquetes).

Para correr la solución metaheurística al problema usando el algoritmo simulated annealing, usar el comando 
```python3 SimulatedAnnealing.py```
Con este comando, se correrá automáticamente la versión larga (25 paquetes).

La salida de los programas es una lista de cómo se acomodaron los paquetes, el costo en dólares de empacarlos y el tiempo transcurrido.