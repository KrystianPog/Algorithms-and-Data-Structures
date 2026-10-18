# lista 3 zadanie 7

import re
from lista_3 import Stack

def check_parenthesis(file: str) -> bool:
    """Checks if html file has proper tags"""
    document = open(file, 'r')
    content = document.read()
    tags = re.findall('\<[a-zA-Z]+.*?\>|\</[a-zA-Z]+.*?\>', content)

    stack = Stack()
    for tag in tags:
        if tag.count('/') == 0:
            stack.push(tag)

        else:
            tag = tag.replace('/', '')
            tag = tag.replace('>', '')

            if len(stack) > 0 and stack.top().count(tag):
                stack.pop()
            else:
                return False

    if len(stack) == 0:
        return True
    else:
        return False

if __name__ == '__main__':
    print(f'Czy tagi w "dokument_1.html" są poprawne: {check_parenthesis("dokument_1.html")}')
    print(f'Czy tagi w "dokument_2.html" są poprawne: {check_parenthesis("dokument_2.html")}')
    print(f'Czy tagi w "dokument_3.html" są poprawne: {check_parenthesis("dokument_3.html")}')