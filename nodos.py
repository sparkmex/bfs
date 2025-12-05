import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections import deque

# Crear el grafo
G = nx.Graph()
G.add_edges_from([
    ('A', 'B'),
    ('A', 'C'),
    ('B', 'D'),
    ('C', 'D'),
    ('C', 'E'),
    ('E', 'G'),
    ('G', 'I'),
    ('G', 'X'),
    ('X', 'Z'),
    ('C', 'Z'),


])

start_node = 'X'  # Cambia esto
pos = nx.spring_layout(G, seed=42)

# Algoritmo BFS para animación s
def bfs_step_by_step(graph, start):
    visited = set([start])
    queue = deque([start])
    distances = {start: 0}
    parents = {start: None}
    steps = []
    
    while queue:
        current = queue.popleft()
        
        # Explorar vecinos
        for neighbor in graph.neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                distances[neighbor] = distances[current] + 1
                parents[neighbor] = current
                
                # Guardar estado actual para animación
                steps.append({
                    'current': current,
                    'exploring': neighbor,
                    'distances': distances.copy(),
                    'visited': visited.copy(),
                    'queue': list(queue.copy())
                })
    
    return steps, distances, parents

# Función para reconstruir el camino desde inicio hasta un nodo
def get_path(parents, node, start):
    path = []
    current = node
    while current is not None:
        path.append(current)
        current = parents[current]
    return ' → '.join(reversed(path))

# Preparar animación
steps, distances, parents = bfs_step_by_step(G, start_node)

# Imprimir resultado final
print("=" * 30)
print(f"== RESULTADO FINAL BFS desde {start_node} ===")
print("=" * 30)
for node in sorted(distances.keys()):
    path = get_path(parents, node, start_node)
    print(f"{node}: distancia = {distances[node]}, camino = {path}")

fig, ax = plt.subplots(figsize=(16, 10))

def update(frame):
    ax.clear()
    
    # Si es el último frame, mostrar el resultado final
    if frame == len(steps):
        # Dibujar el grafo completo
        nx.draw_networkx_edges(G, pos, ax=ax, width=2, edge_color='gray')
        nx.draw_networkx_nodes(G, pos, ax=ax, node_size=1500, 
                              node_color='lightblue', edgecolors='black', linewidths=2)
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=12, font_weight='bold')
        
        # Crear texto con resultado final
        result_text = f"== RESULTADO FINAL BFS desde {start_node} ===\n"
        result_text += "=" * 45 + "\n"
        for node in sorted(distances.keys()):
            path = get_path(parents, node, start_node)
            result_text += f"{node}: distancia = {distances[node]}, camino = {path}\n"
        
        ax.text(0.98, 0.98, result_text, transform=ax.transAxes,
                fontsize=11, verticalalignment='top', horizontalalignment='right',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9),
                family='monospace')
        
        ax.set_title('== RESULTADO FINAL BFS ==', fontsize=16, fontweight='bold', pad=20)
        ax.axis('off')
    else:
        step = steps[frame]
        
        # Dibujar todas las aristas en gris
        nx.draw_networkx_edges(G, pos, ax=ax, width=1, alpha=0.2, edge_color='gray')
        
        # Dibujar nodos según estado
        node_colors = []
        for node in G.nodes():
            if node == start_node:
                node_colors.append('red')
            elif node in step['visited']:
                if node == step['current']:
                    node_colors.append('orange')
                elif node == step['exploring']:
                    node_colors.append('yellow')
                else:
                    # Color por distancia
                    dist = step['distances'].get(node, 0)
                    intensity = max(0.2, 1 - dist * 0.3)
                    node_colors.append((intensity, intensity, 1))
            else:
                node_colors.append('lightgray')
        
        nx.draw_networkx_nodes(G, pos, ax=ax, node_size=1500, 
                              node_color=node_colors, edgecolors='black')
        
        # Etiquetas con distancias
        labels = {}
        for node in G.nodes():
            if node in step['distances']:
                labels[node] = f"{node}\nd={step['distances'][node]}"
            else:
                labels[node] = node
        
        nx.draw_networkx_labels(G, pos, labels, ax=ax, font_size=11)
        
        # Título informativo
        ax.set_title(f'Paso {frame+1}: Explorando desde {step["current"]} → {step["exploring"]}\n'
                    f'Distancia actual: {step["distances"][step["exploring"]]}', 
                    fontsize=14, fontweight='bold')
        ax.axis('off')


# Crear animación (incluir un frame adicional para el resultado final)
ani = animation.FuncAnimation(fig, update, frames=len(steps) + 1, 
                            interval=1500, repeat=False)
plt.show()
