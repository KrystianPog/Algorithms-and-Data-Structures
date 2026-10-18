# lista 6 zadanie 5

from zad_603 import Graph_with_bfs_and_dfs

def find_shortest_path(graph: Graph_with_bfs_and_dfs, start, stop):
        """finds the shortest path bettwen given vertexes"""
        start_vert = graph.get_vertex(start)
        if start == stop:
            paths_list = []
            for nbr in start_vert.get_connections():
                if nbr == start_vert:
                    return f'{start} -> {start}'
                elif '-x->' not in find_shortest_path(graph, nbr.id, start):
                    path = find_shortest_path(graph, nbr.id, start)
                    steps_nr = path.count('->')
                    paths_list.append((steps_nr, path))
            if len(paths_list):
                paths_list.sort()
                return f'{start} -> {paths_list[0][1]}'
            else:
                return f'{start} -x-> {start}'

        steps = f'{start}'
        steps_list = []

        graph.bfs(start_vert)
        end_vert = graph.get_vertex(stop)

        while end_vert.get_pred():
            steps_list.append(end_vert.get_id())
            end_vert = end_vert.get_pred()
        steps_list.append(end_vert.get_id())

        steps_list = steps_list[-2:-1-len(steps_list):-1]
        for step in steps_list:
            steps += f' -> {step}'

        if steps == str(start):
            return f'{start} -x-> {stop}'
        else:
            return steps

def find_all_shortest(graph: Graph_with_bfs_and_dfs, start):
    """returns all shortest paths from a starting vertex to all the others"""
    paths_list = []
    for vert in graph.get_vertices():
        path = find_shortest_path(graph, start, vert)
        paths_list.append(path)
    return paths_list

if __name__ == '__main__':
    g = Graph_with_bfs_and_dfs(True)
    g.add_vertex(5)
    g.add_vertex(3)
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

    print(find_shortest_path(g,5,9))
    print(find_all_shortest(g,5))