
import os
import webbrowser
import urllib.parse
import subprocess
import platform
from datetime import datetime
import sys


def interpreter_commande(intention, phrase_user):

    # 1. OUVRIR CHROME
    if intention == "ouvrir_chrome":
        print("Jarvis : Ouverture de Chrome...")
        os.system("start chrome")

    # 2. OUVRIR CALCULATRICE
    elif intention == "ouvrir_calculatrice":
        print("Jarvis : Ouverture de la calculatrice...")
        os.system("start calc")

    # 3. DEMANDER L'HEURE
    elif intention == "demander_heure":
        heure = datetime.now().strftime("%H:%M")
        print(f"Jarvis : Il est {heure}.")

   
    # 4. JOUER UNE MUSIQUE SUR YOUTUBE
    elif intention == "jouer_musique":

        verbes_musique = [
            "jouer", "joue", "lancer", "lance",
            "chanson", "morceau", "playlist",
            "musique", "mettre", "mets",
            "diffuser", "ecouter", "écouter",
            "de", "la", "une", "sur"
        ]

        mots = phrase_user.lower().split()

        recherche = [
            mot for mot in mots
            if mot not in verbes_musique
        ]

        requete = " ".join(recherche)

        if requete:
            print(f"Jarvis : Recherche de {requete} sur YouTube...")

            try:
                resultat = subprocess.run(
                    [
                        sys.executable,
                        "-m",
                        "yt_dlp",
                        f"ytsearch1:{requete}",
                        "--get-id",
                        "--no-warnings",
                        "--no-playlist"
                    ],
                    capture_output=True,
                    text=True,
                    check=True,
                    timeout=30
                )

                video_id = resultat.stdout.strip().splitlines()[0]

                url = (
                    f"https://www.youtube.com/watch?v={video_id}"
                    "&autoplay=1"
                )

                print("Jarvis : Première vidéo trouvée.")
                print("Jarvis : Lancement de la musique...")

                webbrowser.open(url)

            except (subprocess.SubprocessError, IndexError):
                print("Jarvis : Impossible de trouver cette musique.")

        else:
            print("Jarvis : Quelle musique veux-tu écouter ?")


    # 5. ARRETER LA MUSIQUE
    elif intention == "arreter_musique":

        print("Jarvis : Fermeture des navigateurs...")

        navigateurs = [
            "chrome.exe",
            "msedge.exe",
            "firefox.exe",
            "brave.exe",
            "opera.exe"
        ]

        for navigateur in navigateurs:
            subprocess.run(
                ["taskkill", "/F", "/IM", navigateur],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

        print("Jarvis : Navigateurs fermés.")

    # 6. ETEINDRE LE PC
    elif intention == "eteindre_pc":
        print("Jarvis : Extinction du PC dans 30 secondes...")
        os.system("shutdown /s /t 30")

    # 7. METTRE LE PC EN VEILLE
    elif intention == "mise_en_veille_pc":
        print("Jarvis : Mise en veille de l'ordinateur...")
        os.system(
            "rundll32.exe powrprof.dll,SetSuspendState 0,1,0"
        )

    # 8. RECHERCHE GOOGLE
    elif intention == "rechercher_google":

        mots_inutiles = [
            "recherche", "rechercher", "cherche",
            "trouve", "sur", "google", "s'il", "te",
            "plait", "stp", "des", "informations",
            "information"
        ]

        mots = phrase_user.lower().split()
        recherche = [
            mot for mot in mots
            if mot not in mots_inutiles
        ]

        requete = " ".join(recherche)

        if requete:
            print(f"Jarvis : Recherche de {requete} sur Google...")
            query = urllib.parse.quote(requete)
            webbrowser.open(f"https://www.google.com/search?q={query}")
        else:
            print("Jarvis : Que veux-tu rechercher ?")

    # 9. OUVRIR UN DOSSIER
    elif intention == "ouvrir_dossier":

        dossiers = {
            "documents": os.path.join(
                os.path.expanduser("~"), "Documents"
            ),
            "telechargements": os.path.join(
                os.path.expanduser("~"), "Downloads"
            ),
            "downloads": os.path.join(
                os.path.expanduser("~"), "Downloads"
            ),
            "bureau": os.path.join(
                os.path.expanduser("~"), "Desktop"
            ),
            "images": os.path.join(
                os.path.expanduser("~"), "Pictures"
            ),
            "musique": os.path.join(
                os.path.expanduser("~"), "Music"
            )
        }

        mots = phrase_user.lower().split()
        dossier_trouve = None

        for nom, chemin in dossiers.items():
            if nom in mots:
                dossier_trouve = chemin
                break

        if dossier_trouve and os.path.isdir(dossier_trouve):
            print(f"Jarvis : Ouverture du dossier {nom}...")
            os.startfile(dossier_trouve)
        else:
            print("Jarvis : Je n'ai pas trouvé ce dossier.")

    # 10. OUVRIR UN LOGICIEL
    elif intention == "ouvrir_application":

        applications = {
            "bloc-notes": "notepad",
            "bloc notes": "notepad",
            "notepad": "notepad",
            "calculatrice": "calc",
            "vscode": "code",
            "visual studio code": "code",
            "word": "winword",
            "excel": "excel",
            "paint": "mspaint",
            "paint 3d": "mspaint",
            "powershell": "powershell"
        }

        phrase = phrase_user.lower()
        application = None

        for nom, commande in applications.items():
            if nom in phrase:
                application = commande
                break

        if application:
            print(f"Jarvis : Ouverture de {application}...")
            try:
                subprocess.Popen(
                    ["cmd", "/c", "start", "", application]
                )
            except OSError:
                print("Jarvis : Impossible d'ouvrir cette application.")
        else:
            print("Jarvis : Je ne connais pas cette application.")

    # 11. FAIRE UNE CAPTURE D'ECRAN
    elif intention == "capture_ecran":

        bureau = os.path.join(
            os.path.expanduser("~"), "Desktop"
        )

        nom_fichier = datetime.now().strftime(
            "capture_%Y%m%d_%H%M%S.png"
        )

        chemin = os.path.join(bureau, nom_fichier)

        commande = (
            "Add-Type -AssemblyName System.Windows.Forms; "
            "Add-Type -AssemblyName System.Drawing; "
            "$ecran = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds; "
            "$image = New-Object System.Drawing.Bitmap "
            "($ecran.Width, $ecran.Height); "
            "$graphique = [System.Drawing.Graphics]::FromImage($image); "
            "$graphique.CopyFromScreen($ecran.Location, "
            "[System.Drawing.Point]::Empty, $ecran.Size); "
            f"$image.Save('{chemin}', "
            "[System.Drawing.Imaging.ImageFormat]::Png); "
            "$graphique.Dispose(); $image.Dispose()"
        )

        try:
            subprocess.run(
                ["powershell", "-NoProfile", "-Command", commande],
                check=True,
                capture_output=True,
                text=True
            )
            print(f"Jarvis : Capture enregistrée : {chemin}")
        except subprocess.CalledProcessError:
            print("Jarvis : Impossible de réaliser la capture.")

    # 12. INFORMATIONS SYSTEME
    elif intention == "informations_systeme":

        print("\n===== INFORMATIONS DU PC =====")
        print("Système :", platform.system())
        print("Version :", platform.version())
        print("Ordinateur :", platform.node())
        print("Processeur :", platform.processor())
        print("Architecture :", platform.architecture()[0])

        try:
            resultat = subprocess.check_output(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"
                ],
                text=True
            ).strip()

            ram_gb = round(int(resultat) / (1024 ** 3), 2)
            print("Mémoire RAM :", ram_gb, "Go")

        except (ValueError, subprocess.SubprocessError):
            print("Mémoire RAM : information indisponible")

        print("==============================")

    # 13. VERROUILLER LE PC
    elif intention == "verrouiller_pc":

        print("Jarvis : Verrouillage de la session...")
        os.system("rundll32.exe user32.dll,LockWorkStation")

    # COMMANDE INCONNUE
    else:
        print("Jarvis : Je ne connais pas cette action.")
