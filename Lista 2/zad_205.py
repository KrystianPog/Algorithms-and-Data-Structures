# lista 2 zadanie 5

def palindrom(word: str) -> bool:
    """Checks if a word is a palindrom"""
    n = len(word)
    word.lower()
    if n == 0 or n==1:
        return True

    if word[0] == word[n-1]:
        word = word.rsplit(word[0],1)[0]
        word = word.split(word[0],1)[1]
        return palindrom(word)

    else:
        return False

if __name__ == "__main__":
    print(palindrom("klaklk"))