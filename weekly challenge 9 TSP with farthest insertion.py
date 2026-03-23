import numpy as np
import math
import matplotlib.pyplot as plt

# Weekly Challenge 9 TSP with Farthest Insertion
# Author: Ing. Arturo Javier Borbon Rojas

# 1. Load X and Y nodes
print("---------------")

# Load nodes
# pdf nodes
#nodosx=[12,5,9,7,2]
#nodosy=[10,14,11,5,12]

# test nodes
#nodosx=[1,4,3,4,5]
#nodosy=[1,3,3,4,5]

# Use pseudorandom data
nodosx = np.random.randint(0, 10, 15)
nodosy = np.random.randint(0, 10, 15)

# 1.2 Print unsorted nodes
print("Unsorted nodes: ", nodosx, nodosy)
print("--------------------------")

# 1.3 Join X and Y nodes in a list called combined nodes
nodos_combinados = list(zip(nodosx, nodosy))
print("Combined nodes:", nodos_combinados)
print("--------------------------")

# 1.4 Create an empty list to store data
nodos_con_datos = []

# 1.5 For each X and Y node, calculate its Euclidean distance from the origin
for x, y in nodos_combinados:
    distancia = math.sqrt(x**2 + y**2)
    nodos_con_datos.append({
        "coord": (x, y),
        "dist": distancia
    })

# 1.6 Print the calculated distances.    
print("The node distances are: ", nodos_con_datos)
print("--------------------------")

# 1.7 Define the insertion sort function
def insertion_sort(lista):
    for i in range(1, len(lista)):
        key = lista[i]
        j = i - 1
        while j >= 0 and key["dist"] < lista[j]["dist"]:
            lista[j+1] = lista[j]
            j -= 1
        lista[j+1] = key

# 1.8 Use insertion sort function.
insertion_sort(nodos_con_datos)
print("Sorted list:", nodos_con_datos)
print("------------------------------")

# 1.9 Print the sorted nodes
print(f"{'Coordinate':<15} | {'Distance':<10}")
print("-" * 30)
for nodo in nodos_con_datos:
    print(f"{str(nodo['coord']):<15} | {nodo['dist']:.4f}")

# 2. Calculate normal distance
distancia_recorrida = 0

for i in range(len(nodos_combinados) - 1):
    p1 = nodos_combinados[i]
    p2 = nodos_combinados[i+1]
    distancia_recorrida += math.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2)

# 2.1 Add the distance from the last node to the first to close the cycle
p_final = nodos_combinados[-1]
p_inicio = nodos_combinados[0]
distancia_recorrida += math.sqrt((p_inicio[0]-p_final[0])**2 + (p_inicio[1]-p_final[1])**2)

print("---------------------")
print("The traveled distance is: ", distancia_recorrida)

x_ord = [nodo["coord"][0] for nodo in nodos_con_datos]
y_ord = [nodo["coord"][1] for nodo in nodos_con_datos]

# 2.2 Calculate sorted distance
distancia_ruta = 0
for i in range(len(nodos_con_datos)-1):
    punto_a = nodos_con_datos[i]["coord"]
    punto_b = nodos_con_datos[i+1]["coord"]
    distancia_ruta += math.sqrt((punto_b[0]-punto_a[0])**2 + (punto_b[1]-punto_a[1])**2)
    
# ADD THE RETURN TO THE START TO CLOSE THE SORTED CYCLE 
p_fin_ord = nodos_con_datos[-1]["coord"]
p_ini_ord = nodos_con_datos[0]["coord"]
d = math.sqrt((p_fin_ord[0]-p_ini_ord[0])**2 + (p_ini_ord[1]-p_fin_ord[1])**2)
print("Sorted route distance is: ", distancia_ruta)

ahorro = (1 - (distancia_ruta / distancia_recorrida)) * 100
print(f"The savings are {ahorro:.2f}%")
print("---------------------")

# 3. Graph nodes
plt.scatter(nodosx, nodosy, s=40, marker="*", color="blue")
plt.plot(nodosx, nodosy, linestyle="-", color="red", label=f"Original Route: {distancia_recorrida:.2f} u", alpha=0.5)

# 3.1 Graph the route that connects the points according to the algorithm's order
plt.plot(x_ord, y_ord, linestyle=":", color="green", label=f"Optimal Route: {distancia_ruta:.2f} u", alpha=0.7)

# 3.2 Label nodes in order:
for i, (xi, yi) in enumerate(zip(x_ord, y_ord)):
    plt.text(xi + 0.1, yi + 0.01, str(i), fontsize=12, color="green")

for i, (xi, yi) in enumerate(zip(nodosx, nodosy)):
    plt.text(xi - 0.1, yi - 0.01, str(i), fontsize=12, color="red")

# Add the first point at the end to close the line on the map
plt.plot(x_ord + [x_ord[0]], y_ord + [y_ord[0]], linestyle=":", color="green", label=f"Savings: {ahorro:.2f}%")

# 3.3 Titles
plt.title("TSP Route with Distance Sorting Heuristic")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.legend()

# 3.4 Limits with variable to adjust the chart size according to the data
plt.xlim(min(nodosx)-1, max(nodosx)+1)
plt.ylim(min(nodosy)-1, max(nodosy)+1)

# 3.5 Show grid
plt.grid(True, alpha=0.5)

# 3.6 Show graph
plt.show()