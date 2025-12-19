import pandas as pd
import pywhatkit as kit
import time

# Charger le fichier Excel
df = pd.read_excel("Marketing_digital.xlsx")  # Remplace par le nom de ton fichier

# Boucle sur chaque contact
for index, row in df.iterrows():
    nom = str(row['NOM'])
    prenom = str(row['Prénom'])
    numero = str(row['Téléphone'])

    # Ajouter indicatif pays si absent
    if not numero.startswith('+'):
        numero = '+221' + numero  # à adapter selon le pays

    # Message multi-lignes
    message = f"""
Bonjour {prenom} {nom},

Suite à l’étude de ton formulaire de candidature et à la réunion d’information, nous avons le plaisir de t’informer que tu as été sélectionné(e) pour participer à l’immersion Thiès Kaay Ñu Coder – Parcours Marketing Digital.
Afin de confirmer définitivement ta participation, merci de remplir obligatoirement le formulaire suivant avant ce soir :
--> lien du formulaire :: https://docs.google.com/forms/d/e/1FAIpQLScScrSvw8J4Uf263Xk7I9q5oltlVvNOqPBoRs_Ko7yLv-37oQ/viewform?usp=dialog
Les horaires et les détails pratiques de l’immersion te seront communiqués ultérieurement.
Nous comptons sur ton sérieux et ton engagement.
Bienvenue dans une immersion orientée pratique, projets réels et posture professionnelle.

Équipe Thiès Kaay Ñu Coder / Wommate

"""

    try:
        # Envoi instantané
        kit.sendwhatmsg_instantly(numero, message, wait_time=10, tab_close=True)
        print(f"Message envoyé à {nom} ({numero})")
    except Exception as e:
        print(f"Erreur pour {nom} ({numero}): {e}")

    # Petit délai entre chaque envoi pour éviter de surcharger WhatsApp
    time.sleep(5)
