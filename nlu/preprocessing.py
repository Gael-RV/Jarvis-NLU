
import re
import unicodedata


def nettoyer_phrase(phrase):

    # Convertir en minuscules
    phrase = phrase.lower()

    # Supprimer les accents
    phrase = unicodedata.normalize("NFD", phrase)
    phrase = "".join(
        caractere for caractere in phrase
        if unicodedata.category(caractere) != "Mn"
    )

    # Supprimer la ponctuation
    phrase = re.sub(r"[^a-z0-9\s]", "", phrase)

    # Supprimer les espaces inutiles
    phrase = " ".join(phrase.split())

    # Découper la phrase en mots
    return phrase.split()


def construire_vocabulaire(commandes):

    vocabulaire = set()

    for commande in commandes:
        mots = nettoyer_phrase(commande)
        vocabulaire.update(mots)

    return sorted(vocabulaire)


def vectoriser(phrase, vocabulaire):

    mots = nettoyer_phrase(phrase)

    vecteur = []

    for mot in vocabulaire:
        if mot in mots:
            vecteur.append(1)
        else:
            vecteur.append(0)

    return vecteur
