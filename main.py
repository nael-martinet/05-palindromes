""" Fonction secondaire """


def ispalindrome(p: str) -> bool:
    """fonction permettant si la chaine de cractere est un palindrome ou non
    Args:
        p (str): la chaîne de character à tester
    Returns:
        bool: true si p est un palindrome, false sinon
    """
    dictionnaire = str.maketrans({"é" : "e", "è" : "e","ê" : "e", "ë" : "e","ô" : "o",
                           "à" : "a", " " : "", "-" : "", ",":"", "'": "", "!" : "",
                             "?" : "", ":" : "", "ç" : "c"})

    i = p.lower().translate(dictionnaire) #traduction de la chaîne p en une chaîne comparable

    return i == i[::-1]

#### Fonction principale


def main():

    """la fonction main"""

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))

if __name__ == "__main__":
    print(ispalindrome("Ésope reste ici et se repose"))
