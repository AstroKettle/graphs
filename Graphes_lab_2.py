import networkx as nx
import matplotlib.pyplot as plt
import numpy as np


G = nx.Graph()
indexes = [(16-i,50-i) for i in range(0,17)]
print(indexes)

G.add_nodes_from(range(50))
hub = [i for i in range(33,16,-1)]
print(hub)

for i in range(len(hub)):
    for i, k in indexes:
        G.add_edge(hub[0], i)
        G.add_edge(hub[0], k)
    print(hub)
    print(indexes)
    indexes.pop(0)
    hub.pop(0)
    
# Для плавности
G.add_edges_from([(0,34),(1,35),(2,36)])
    
nx.draw_networkx(G, pos=nx.spring_layout(G))

centrality = nx.eigenvector_centrality_numpy(G)  

cent_vals = [centrality[i] for i in range(51)]
print(cent_vals)
n = len(cent_vals)
indices = np.arange(n)

plt.figure(figsize=(10, 6))

plt.plot(indices, cent_vals, marker='o', linestyle='-', color='steelblue', 
         linewidth=2, markersize=6, label='Центральность')

plt.xlabel('Индекс вершины', fontsize=12)
plt.ylabel('Значение центральности', fontsize=12)
plt.title('Зависимость мер центральности от индексов вершин', fontsize=14)
plt.grid(True, alpha=0.3, linestyle='--')
plt.xticks(indices)

for i, v in enumerate(cent_vals):
    plt.text(i, v + 0.02, f'{v:.2f}', ha='center', fontsize=9)

plt.legend()
plt.tight_layout()
plt.show()

