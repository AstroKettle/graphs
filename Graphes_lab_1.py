import networkx as nx
import matplotlib.pyplot as plt
import numpy as np


n = int(input("Введите кол-во вершин: "))
print("Введите матрицу смежности графа:")
Graph = [[int(x) for x in input().split()] for _ in range(n)]

INF = 1e8
n = len(Graph)
visited = [False] * n
R = [INF] * n


def goFrom(start):
    
    current = start
    distmin = INF
    
    for i in range(n):
        if (not visited[i]) and R[i] < distmin:
            distmin = R[i]
            current = i

    return current
    

def dijkstr(start, G):
    
    R[start] = 0
    
    while False in visited:
        cur = goFrom(start)

        for i in range(n):
            if G[cur][i] != 0 and (not visited[i]):
                R[i] = min(R[i], R[cur] + G[cur][i])
        visited[cur] = True


def visualizeGraph(Graph):
    
    NGraph = np.array(Graph)
    G = nx.from_numpy_array(NGraph)
    
    edge_labels = nx.get_edge_attributes(G, "weight")
    pos = nx.circular_layout(G)
    
    nx.draw(G, pos, with_labels = True)
    nx.draw_networkx_edge_labels(G, pos, edge_labels, font_color="red", font_size=16)

    
def main():
    start = int(input("Введите исходную вершину: "))
    dijkstr(start, Graph)
    visualizeGraph(Graph)
    return R


print(main())
plt.show()
