# lista 6 zadanie 6

from zad_603 import Graph_with_bfs_and_dfs
from zad_605 import find_shortest_path

def miss_and_can_Graph(miss: int, can: int):
    """creates a graph of all states of missionaries and canibal problem represented as a tupple (miss, can, boat),
       where miss is a number of missionaries, can is a number of canibals and boat is a state of boat (1-starting coast, 0-target coast)"""
    g = Graph_with_bfs_and_dfs(True)
    state_list = [(miss, can, 1)]
    start = 0
    stop = len(state_list)
    while True:
        for i in range(start, stop):
            state = state_list[i]
            for j in gen_legal_moves(*state[0:3], miss, can):
                g.add_edge(state, j)
                if j not in state_list:
                    state_list.append(j)
        if stop == len(state_list):
            break
        start = stop - 1
        stop = len(state_list)

    return g

def gen_legal_moves(x: int, y: int, boat: bool, max_x: int, max_y: int):
    """generates all legal states of missionaries, canibals and boat tuple"""
    new_state = []
    moves = [(1,0,1), (2,0,1), (0,1,1), (0,2,1), (1,1,1)]
    for i in moves:
        if boat == 0:
            new_x = x + i[0]
            new_y = y + i[1]
            new_boat = 1
        else:
            new_x = x - i[0]
            new_y = y - i[1]
            new_boat = 0

        if legal(new_x, new_y, max_x, max_y):
            new_state.append((new_x, new_y, new_boat))
    return new_state

def legal(x: int, y: int, max_x: int, max_y: int):
    """checks if a state is legal"""
    if x >= 0 and y >= 0 and x <= max_x and y <= max_y:
        if (max_x-x == 0 or max_x-x >= max_y-y) and (x == 0 or x >= y):
            return True 
        else:
            return False
    else:
        return False

if __name__ == '__main__':
    g = miss_and_can_Graph(3,3)
    print(find_shortest_path(g, (3,3,1), (0,0,0)))