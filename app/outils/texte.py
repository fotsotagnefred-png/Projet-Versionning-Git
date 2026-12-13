import unicodedata


def est_palindrome(mot: str) -> bool:
    nettoye = "".join(c.lower() for c in mot if c.isalnum())
    if not nettoye:
        raise ValueError("Le mot ne peut pas être vide")
    return nettoye == nettoye[::-1]


def compter_voyelles(texte: str) -> int:
    if not texte.strip():
        raise ValueError("Le texte ne peut pas être vide")
    sans_accents = unicodedata.normalize("NFD", texte.lower())
    return sum(1 for c in sans_accents if c in "aeiou")


def inverser(texte: str) -> str:
    if not texte.strip():
        raise ValueError("Le texte ne peut pas être vide")
    return texte[::-1]