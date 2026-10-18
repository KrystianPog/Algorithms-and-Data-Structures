# lista 6 zadanie 2

from zad_601 import Graph

def show_graph(G: Graph):
    """represents a directed graph in dot language"""
    if G.is_directed():
        digraph = 'digraph {\n'
        for vertex in G:
            for neighbor in vertex.get_connections():
                digraph += f'"{vertex.get_id()}" -> "{neighbor.get_id()}"; \n'
        digraph += '}'
        return digraph
    else:
        graph = 'graph {\n'
        for vertex in G:
            for neighbor in vertex.get_connections():
                if f'"{neighbor.get_id()}" -- "{vertex.get_id()}";' not in graph:
                    graph += f'"{vertex.get_id()}" -- "{neighbor.get_id()}"; \n'
        graph += '}'
        return graph

if __name__ == '__main__':
    g = Graph()
    for i in range(6):
        g.add_vertex(i)
    g.add_edge(0,1,5)
    g.add_edge(0,5,2)
    g.add_edge(1,2,4)
    g.add_edge(2,3,9)
    g.add_edge(3,4,7)
    g.add_edge(3,5,3)
    g.add_edge(4,0,1)
    g.add_edge(5,4,8)
    g.add_edge(5,2,1)

    print(show_graph(g))