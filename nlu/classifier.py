
import csv
import math
import os

from collections import Counter

from nlu.preprocessing import (
    construire_vocabulaire,
    vectoriser
)


class ClassificateurKNN:

    def __init__(self, chemin_dataset, k=3):

        self.k = k
        self.commandes = []
        self.intentions = []
        self.vocabulaire = []

        self.charger_dataset(chemin_dataset)

    # Charger les données d'apprentissage
    def charger_dataset(self, chemin_dataset):

        with open(
            chemin_dataset,
            "r",
            encoding="utf-8"
        ) as fichier:

            lecteur = csv.DictReader(fichier)

            for ligne in lecteur:

                self.commandes.append(ligne["commande"])
                self.intentions.append(ligne["intention"])

        # Construire le vocabulaire
        self.vocabulaire = construire_vocabulaire(
            self.commandes
        )

        # Transformer les commandes en vecteurs
        self.vecteurs = [
            vectoriser(commande, self.vocabulaire)
            for commande in self.commandes
        ]

        print(f"[INFO] Dataset chargé : {len(self.commandes)} commandes")
        print(f"[INFO] Vocabulaire : {len(self.vocabulaire)} mots")
        print(f"[INFO] Nombre de voisins K : {self.k}")

    # Calculer la distance euclidienne
    def distance_euclidienne(self, vecteur1, vecteur2):

        somme = 0

        for i in range(len(vecteur1)):

            difference = vecteur1[i] - vecteur2[i]

            somme += difference ** 2

        return math.sqrt(somme)

    # Identifier les K voisins les plus proches
    def trouver_voisins(self, commande):

        vecteur_user = vectoriser(
            commande,
            self.vocabulaire
        )

        distances = []

        for i, vecteur_dataset in enumerate(self.vecteurs):

            distance = self.distance_euclidienne(
                vecteur_user,
                vecteur_dataset
            )

            distances.append({
                "commande": self.commandes[i],
                "intention": self.intentions[i],
                "distance": distance
            })

        # Trier les distances de la plus petite à la plus grande
        distances.sort(key=lambda element: element["distance"])

        # Garder les K voisins les plus proches
        voisins = distances[:self.k]

        return voisins

    # Prédire l'intention
    def predire(self, commande, seuil=1.2):
      voisins = self.trouver_voisins(commande)

      distance_minimale = voisins[0]["distance"]

      if distance_minimale > seuil:
        return "inconnue", voisins

      votes = Counter(
        voisin["intention"]
        for voisin in voisins
       )

      intention_predite = votes.most_common(1)[0][0]

      return intention_predite, voisins