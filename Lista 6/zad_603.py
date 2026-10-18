# lista 6 zadanie 3

from zad_601 import Graph

class Graph_with_bfs_and_dfs(Graph):
    def bfs(self, start):
        """breath first search of a graph"""
        for vertex in self:
            vertex.set_color('white')
            vertex.set_pred(None)
            vertex.set_distance(0)
        vert_queue = [start]
        while len(vert_queue):
            current_vert = vert_queue.pop(0)
            for nbr in current_vert.get_connections():
                if (nbr.get_color() == 'white'):
                    nbr.set_color('gray')
                    nbr.set_distance(current_vert.get_distance() + 1)
                    nbr.set_pred(current_vert)
                    vert_queue.append(nbr)
            current_vert.set_color('black')

    def dfs(self):
        """depth first search of a graph"""
        for vertex in self:
            vertex.set_color('white')
            vertex.set_pred(-1)
        for vertex in self:
            if vertex.get_color() == 'white':
                self.dfsvisit(vertex)

    def dfsvisit(self, start_vertex):
        """deapth first search form a given start_vertex"""
        start_vertex.set_color('gray')
        self.time += 1
        start_vertex.set_discovery(self.time)
        for next_vertex in start_vertex.get_connections():
            if next_vertex.get_color() == 'white':
                next_vertex.set_pred(start_vertex)
                self.dfsvisit(next_vertex)
        start_vertex.set_color('black')
        self.time += 1
        start_vertex.set_finish(self.time)


if __name__ == '__main__':
    g = Graph_with_bfs_and_dfs()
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

    g.bfs(g.get_vertex(0))