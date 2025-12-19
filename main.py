import pandas as pd
import pywhatkit as kit
import time

# Charger le fichier Excel
df = pd.read_excel("contact12h00.xlsx")  # Remplace par le nom de ton fichier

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

Ceci est un rappel officiel concernant la réunion d’information relative à l’immersion Thiès Kaay Ñu Coder.

Date : Vendredi 19
Heure : 12h00 précises
Localisation : https://maps.app.goo.gl/mGJ4Edfbw9ShaoPr5

⚠️ Les retards ne seront pas tolérés.

Un email de convocation a déjà été envoyé.
Toutefois, pour les personnes ne l’ayant pas reçu, ce présent message tient lieu de convocation et vous permet d’intégrer la réunion.

La présence est obligatoire pour tous les candidats concernés.

Afin de ne manquer aucune information, merci de rejoindre dès maintenant notre groupe WhatsApp officiel (canal principal de communication) :
https://chat.whatsapp.com/KKvSE75x9ID0xZIXORmmpp?mode=hqrc

Vous pouvez également nous suivre sur nos réseaux sociaux pour rester informé de nos activités :
https://wommate.tech/linktree

Nous comptons sur votre ponctualité et votre présence.

Cordialement,
L’équipe Wommate
Immersion Thiès Kaay Ñu Coder
"""

    try:
        # Envoi instantané
        kit.sendwhatmsg_instantly(numero, message, wait_time=10, tab_close=True)
        print(f"Message envoyé à {nom} ({numero})")
    except Exception as e:
        print(f"Erreur pour {nom} ({numero}): {e}")

    # Petit délai entre chaque envoi pour éviter de surcharger WhatsApp
    time.sleep(5)
