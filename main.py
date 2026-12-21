
import os

from nlu.classifier import ClassificateurKNN
from actions.execution import interpreter_commande


# Chemin du projet
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET = os.path.join(
    BASE_DIR,
    "data",
    "dataset.csv"
)


# Initialisation du classificateur KNN
knn = ClassificateurKNN(
    chemin_dataset=DATASET,
    k=3
)


print("\n================================")
print("       JARVIS NLU - ASSISTANT")
print("================================")
print("Jarvis : Bonjour Monsieur !")
print("Jarvis : Je suis prêt à recevoir vos commandes.")
print("Tapez 'quitter' pour arrêter Jarvis.")


# Boucle principale
while True:

    commande = input("\nVous : ").strip()

    # Quitter le programme
    if commande.lower() in ["quitter", "exit", "stop jarvis"]:
        print("Jarvis : À bientôt Monsieur !")
        break

    # Ignorer les commandes vides
    if not commande:
        print("Jarvis : Je n'ai reçu aucune commande.")
        continue

    # Classification KNN
    intention, voisins = knn.predire(commande)

    print("\n===== RESULTAT KNN =====")
    print("Commande :", commande)

    if intention == "inconnue":

        print("Jarvis : Désolé, je n'ai pas compris votre commande.")

    else:

        print("Intention détectée :", intention)

        # Afficher les 3 voisins les plus proches
        print("\nLes 3 voisins les plus proches :")

        for voisin in voisins:
            print("--------------------------")
            print("Commande :", voisin["commande"])
            print("Intention :", voisin["intention"])
            print("Distance :", round(voisin["distance"], 3))

        # Exécuter l'action correspondante
        print("\n===== EXECUTION =====")

        interpreter_commande(
            intention,
            commande
        )
