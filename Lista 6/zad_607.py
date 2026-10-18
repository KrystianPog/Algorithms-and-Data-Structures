#lista 6 zadanie 7

from zad_603 import Graph_with_bfs_and_dfs
from zad_605 import find_all_shortest

def water_Graph(max_x: int, max_y: int):
    """creates a graph of all states of water containers represented as a tuple with max capacity max_x and max_y"""
    g = Graph_with_bfs_and_dfs(True)
    state_list = [(0,0)]
    start = 0
    stop = len(state_list)
    while True:
        for i in range(start, stop):
            state = state_list[i]
            for j in gen_legal_moves(*state[0:2], max_x, max_y):
                g.add_edge(state, j)
                if j not in state_list:
                    state_list.append(j)
        if stop == len(state_list):
            break
        start = stop - 1
        stop = len(state_list)

    return g

def gen_legal_moves(x: int, y: int, max_x: int, max_y: int):
    """generates legal pours of water"""
    new_state = [(max_x,y), (x,max_y), (0,y), (x,0)]
    if x+y > max_x:
        if x != max_x:
            new_state.append((max_x, y-(max_x-x)))
    else:
        new_state.append((x+y,0))
    if x+y > max_y:
        if y != max_y:
            new_state.append((x-(max_y-y), max_y))
    else:
        new_state.append((0,x+y))

    return [value for value in new_state if value != (x,y)]

if __name__ == '__main__':
    g = water_Graph(3,4)
    paths = []
    for i in find_all_shortest(g,(0,0)):
        if i.count('2'):
            paths.append((i.count(' ->'), i))

    paths.sort()
    print(paths[0][1])