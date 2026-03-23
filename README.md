# Weekly-Challenge-9-TSP-with-Farthest-Insertion
For Week 9, I tackled a classic optimization challenge: the **Traveling Salesperson Problem (TSP)**. The goal is to find the shortest possible route that visits a set of given nodes and returns to the origin.

Since finding the absolute perfect route (Brute Force) becomes computationally impossible as the number of nodes grows (it's an NP-Hard problem), we use **Heuristics** to find a "good enough" solution quickly. 

In this script, I implemented a spatial heuristic: sorting the nodes based on their Euclidean distance from the origin $(0,0)$ using a custom **Insertion Sort** algorithm.

## ⚙️ How it works
1. **Data Generation:** Random 2D coordinates are generated to represent cities or nodes.
2. **Distance Calculation:** The Euclidean distance $d = \sqrt{x^2 + y^2}$ is calculated for each node.
3. **Insertion Sort:** I wrote an Insertion Sort algorithm from scratch to sort the dictionary of nodes based on their calculated distance.
4. **Route Comparison:** The script calculates the total distance of a completely random path versus the newly sorted path.
5. **Visualization:** Matplotlib plots both routes and calculates the total % of distance saved.

## 🚀 Complexity Analysis
* **Time Complexity:** $O(n^2)$ - The dominant operation here is the **Insertion Sort**, which has a quadratic time complexity in the worst and average cases.
* **Space Complexity:** $O(n)$ - We store the coordinates and distances in auxiliary lists and dictionaries.

## 💻 Code Snippet (Custom Insertion Sort)
```python
def insertion_sort(lista):
    for i in range(1, len(lista)):
        key = lista[i]
        j = i - 1
        while j >= 0 and key["dist"] < lista[j]["dist"]:
            lista[j+1] = lista[j]
            j -= 1
        lista[j+1] = key
Dependencies
Python 3.14.2
NumPy
Math
Matplotlib
