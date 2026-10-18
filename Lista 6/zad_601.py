# lista 6 zadanie 1

import sys

class Vertex:
    def __init__(self,num):
        self.id = num
        self.connected_to = {}
        self.color = 'white'
        self.dist = sys.maxsize
        self.pred = None
        self.disc = 0
        self.fin = 0

    def add_neighbor(self,nbr,weight=0):
        self.connected_to[nbr] = weight
        
    def set_color(self,color):
        self.color = color
        
    def set_distance(self,d):
        self.dist = d

    def set_pred(self,p):
        self.pred = p

    def set_discovery(self,dtime):
        self.disc = dtime
        
    def set_finish(self,ftime):
        self.fin = ftime
        
    def get_finish(self):
        return self.fin
        
    def get_discovery(self):
        return self.disc
        
    def get_pred(self):
        return self.pred
        
    def get_distance(self):
        return self.dist
        
    def get_color(self):
        return self.color
    
    def get_connections(self):
        return self.connected_to.keys()
        
    def get_weight(self,nbr):
        return self.connected_to[nbr]
                
    def __str__(self):
        return str(self.id) + " color: " + self.color + ", disc: " + str(self.disc) + ", fin: " + str(self.fin) + ", dist: " + str(self.dist) + ", pred: \n\t[" + str(self.pred)+ "]\n"
    
    def get_id(self):
        return self.id


class Graph:
    def __init__(self, directed=False):
        self.vert_list = {}
        self.num_vertices = 0
        self.time = 0
        self.directed = directed

    def is_directed(self):
        return self.directed

    def add_vertex(self,key):
        self.num_vertices += 1
        new_vertex = Vertex(key)
        self.vert_list[key] = new_vertex
        return new_vertex

    def get_vertex(self,n):
        if n in self.vert_list:
            return self.vert_list[n]
        else:
            return None

    def __contains__(self,n):
        return n in self.vert_list

    def add_edge(self,f,t,cost=0):
        if f not in self.vert_list:
            nv = self.add_vertex(f)
        if t not in self.vert_list:
            nv = self.add_vertex(t)
        self.vert_list[f].add_neighbor(self.vert_list[t], cost)
        if not self.is_directed():
            self.vert_list[t].add_neighbor(self.vert_list[f], cost)

    def get_vertices(self):
        return self.vert_list.keys()

    def get_edges(self):
        edges = []
        for vertex in self:
            for neighbor in vertex.get_connections():
                if (neighbor.get_id(), vertex.get_id()) not in edges or not self.is_directed():
                    edges.append((vertex.get_id(), neighbor.get_id()))
        return edges

    def __iter__(self):
        return iter(self.vert_list.values())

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

    print(g.get_edges())