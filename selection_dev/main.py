import pandas as pd
import pywhatkit as kit
import time

# Charger le fichier Excel
df = pd.read_excel("selection_dev.xlsx")  # Remplace par le nom de ton fichier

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

Après analyse de ta candidature et suite à la réunion d’information, nous avons le plaisir de t’annoncer que tu as été sélectionné(e) pour l’immersion Thiès Kaay Ñu Coder – Parcours Développement Web & IA.
Pour valider définitivement ta place, merci de remplir le formulaire ci-dessous avant ce soir :
--> https://docs.google.com/forms/d/e/1FAIpQLSdMXvtNmf2aT-txtNr7Jq4UNLm0BaIBw572v70Bpowm5YKbJQ/viewform?usp=dialog
Les horaires et l’organisation détaillée de la semaine te seront communiqués prochainement.
Cette immersion sera intensive, pratique et orientée travail en équipe, projets concrets et méthodes professionnelles.
 Nous comptons sur ton engagement.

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
