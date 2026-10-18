# lista 6 zadanie 4

from zad_603 import Graph_with_bfs_and_dfs
from zad_605 import find_shortest_path

class Graph_with_topological_sort(Graph_with_bfs_and_dfs):
    def topological_sort(self):
        """sorts the graph topologicaly"""
        if self.check_cycle():
            raise ValueError('cannot sort a graph with a cycle')
        self.dfs()
        a = []
        for vertex in self:
            a.append((vertex.get_finish() ,vertex.get_id()))
        a.sort(reverse=True)
        return [val[1] for val in a]

    def check_cycle(self):
        """checks if a graph has a cycle"""
        for vertex in self.get_vertices():
            path = find_shortest_path(self, vertex, vertex)
            if '-x->' not in path:
                return True
        return False

if __name__ == '__main__':
    g = Graph_with_topological_sort(True)
    g.add_vertex(3)
    g.add_vertex(5)
    g.add_vertex(7)
    g.add_vertex(9)
    g.add_vertex(8)
    g.add_vertex(10)
    g.add_vertex(11)
    g.add_vertex(2)

    g.add_edge(7,11)
    g.add_edge(7,8)
    g.add_edge(5,11)
    g.add_edge(11,2)
    g.add_edge(11,9)
    g.add_edge(11,10)
    g.add_edge(3,8)
    g.add_edge(8,9)
    g.add_edge(3,10)

    print(g.topological_sort())

    a = Graph_with_topological_sort(False)
    a.add_edge(1,2)
    a.add_edge(2,1)
    a.add_edge(3,1)
    print(a.topological_sort())