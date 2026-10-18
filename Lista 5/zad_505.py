# lista 5 zadanie 4

from Binary_Tree import BinaryTree

def show_expanding_tree(tree_list: list):
    """Takes a list and shows how a binary tree is build on it"""
    tree = BinaryTree()
    for index, val in enumerate(tree_list):
        tree.add(index, val)
        print(tree)

if __name__ == '__main__':
    show_expanding_tree([30, 40, 24, 58, 48, 26, 11, 13])