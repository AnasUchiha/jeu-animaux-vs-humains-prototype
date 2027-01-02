# Animaux contre Humains (prototype)

Jeu de défense en un seul fichier : des animaux protègent le vieux chêne contre les humains.

**Jouer :** ouvrir `index.html` dans un navigateur. Rien à installer.
Les textes utilisent des polices Google Fonts (une connexion est nécessaire pour les voir).

## Fichiers

- `index.html` : tout le jeu (dessins, sons, musique, niveaux, 6 langues)
- `outils/` : scripts de test et de traduction, inutiles pour jouer

## Tester

Il faut Python 3, Node et Playwright avec Chromium. Après chaque changement :

```
python3 outils/preparer.py              # vérifie la syntaxe et crée la page de test
node outils/tlv.js day-9 roof-5         # joue des niveaux entiers
node outils/clip.js 0 4                 # cherche les dessins coupés (parties 0 à 3)
node outils/fit.js                      # cherche les animaux coupés sur leurs cartes
node outils/allm.js                     # toutes les musiques et tous les cris
node outils/tcode2.js                   # codes secrets
node outils/ciel.js                     # image des 10 spectacles de vague finale
node outils/tondeuses.js                # image des tondeuses de chaque monde
node outils/rallye.js                   # joue les 3 rallyes tout seul
node outils/zigoto.js                   # dialogues, boutique, clés, camionnette et 2e aventure
node outils/aventure2.js                # 2e aventure : 6 animaux imposés, équipe rendue
node outils/tirage.js                   # machine à tirage, chouchou doré, inventions folles
node outils/journal.js                  # journal des mises à jour (ajouter une entrée en haut de JOU à chaque version)
node outils/archives.js                 # machine à remonter le temps : ouvre les 7 anciennes versions (prototype-*.html, beta-*.html)
node outils/faille.js                   # mini-jeu Faille temporelle : 3 niveaux, rembobinage, bulles du passé
node outils/viande.js                   # viande dorée : chaque animal posé sans puis avec bonus
node outils/pouvoir.js                  # cases de pouvoir : réaction en chaîne, porteurs de viande, mini-jeu
node outils/minicases.js                # mini-cases de viande : réserve, achat, boutique, modes
node outils/festin.js                   # festin des animaux, humains brillants, viande au sol
node outils/superattaques.js            # super-attaques du festin et banquet arc-en-ciel
node outils/fusions.js                  # fusions de super-attaques, viseur, carnet
node outils/hybrides.js                 # hybrides : chaque animal en base et en partenaire, labo
node outils/evenement.js                # événement du Nouvel An : niveaux, horloge, cadeaux, dates
node outils/baron.js                    # Baron Minuit, minuit de chaque monde, étoiles, ciel
node outils/musique.js                  # musique : niveau selon la foule, montée et arrivée d'une vague géante
node outils/sauvegarde.js               # sauvegarde relue à l'identique après réouverture
node outils/vorkhane.js                 # niveau Fandoms 40 (combat de boss) : attaques, niveau complet au tapis roulant, cas limites
node outils/supernova.js                # Fandoms 40 : images du prologue à la supernova, puis niveaux complets
node outils/couronne.js                 # Fandoms 40 : mort de Vorkhane, tapis plein, victoire, défaite, nouvelle partie
node outils/hasard40.js 1 4              # Fandoms 40 : parties au hasard avec de vrais appuis, contrôle permanent des anomalies
node outils/duel.js                     # Fandoms 40 : étoiles noires, duel de rayons, cinq étoiles
node outils/boutonfusion.js             # bouton pour activer ou désactiver la fusion des animaux
node outils/fiches.js                   # fiche affichée avant chaque mini-jeu
```

Ajouter des traductions, une ligne par texte (`fr|en|es|pt|ru|zh`) :

```
python3 outils/traductions.py fichier.txt
```
