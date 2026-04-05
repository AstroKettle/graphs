import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

n = 60
p = 0.45

G = nx.erdos_renyi_graph(n, p)
average_degree = np.mean([d for _, d in G.degree()])
theoretical_average_degree = (n - 1) * p

nx.draw(G)
plt.show()
print(f"Средняя степень вершины в созданном графе: {average_degree:.2f}")
print(f"Теоретическая средняя степень вершины: {theoretical_average_degree:.2f}")
