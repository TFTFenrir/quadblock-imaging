# Journal de projet — Ismael KOUBAA 
## Projet
### Objectifs

- Utiliser la récursivité pour représenter des images sous forme de structures hiérarchiques  
- Mettre en œuvre plusieurs notions issues de l’UE d’Algorithmique et de Programmation  
- Documenter l’évolution et l’implémentation du projet de manière structurée  

---

## Tâches à réaliser

- Développer une fonction récursive de découpe d’image  
- Créer une classe `Bloc` représentant une portion d’image :
  - Un bloc peut être uniforme ou non uniforme  
  - Un bloc non uniforme contient quatre sous-blocs  
  - Chaque bloc est défini par des coordonnées `top_left` et `bottom_right`  
  - Possibilité d’évaluer la proximité colorimétrique entre quatre blocs  
- Implémenter une fonction de calcul de la couleur moyenne  
- Implémenter une fonction de comparaison de couleurs par distance (seuil défini)  
- Convertir une image bitmap en une structure de blocs et implémenter l’opération inverse  
- Mettre en place un système de chargement et d’enregistrement d’images  
- Développer l’export et l’import de la structure sous forme de fichier CSV  

---

## Suivi d’avancement

### Semaine du 11/03
- Modification de la classe `Bloc`  
- Finalisation de la fonction `diviseur_de_bloc`  
- Création de la fonction `couleur_proche`  
- Ajout de la méthode de représentation textuelle des blocs (`__repr__`)  

### Semaine du 18/03
- Finalisation complète de la classe `Bloc`  
- Ajout de la méthode `uniform` pour déterminer si un bloc est homogène  
- Création de la fonction `couleur_four_bloc` permettant de calculer la couleur moyenne des quatre sous-blocs  
- Modification de la fonction `diviseur_de_bloc` pour qu’elle prenne un objet `Bloc` en paramètre  
- Début de l’implémentation de la fonction `decoupe_image`  

### Semaine du 25/03
- Modification de la classe `Bloc` afin de permettre la récupération complète d’un bloc avec ses sous-blocs  
- Finalisation de la fonction `decoupe_image` pour générer une structure arborescente complète  
- Début du développement de l’interface en ligne de commande  

### Semaine du 01/04
- Création de la fonction `draw_block`  
- Finalisation de la fonction `decoupe_image`  
- Finalisation de la gestion des paramètres en ligne de commande  
- Début de l’implémentation du système d’export CSV  

---

## Description des fonctions et classes

### `moyennes_couleurs(image, top_left, bottom_right)`  
Calcule la moyenne des composantes RVB des pixels situés dans la zone délimitée par les coordonnées `top_left` et `bottom_right`.  
Retourne un tuple représentant la couleur moyenne.

### `couleur_proche(couleur1, couleur2)`  
Compare deux couleurs et renvoie `True` si leur distance euclidienne dans l’espace RVB est inférieure à un seuil défini, sinon `False`.

### Classe `Bloc`  
Représente une portion d’image définie par :
- Ses coordonnées `top_left` et `bottom_right`  
- Sa couleur moyenne  
- Une éventuelle liste de sous-blocs  

La méthode `uniform()` permet de déterminer si un bloc est homogène en comparant les couleurs de ses sous-blocs.

### `diviseur_de_bloc(bloc)`  
Découpe un bloc en quatre sous-blocs de taille égale et retourne la liste correspondante.

### `couleur_four_bloc(bloc_pere)`  
Calcule la couleur moyenne des quatre sous-blocs d’un bloc parent.

### `decoupe_image(image, ordre)`  
Découpe récursivement une image en sous-blocs jusqu’à atteindre la profondeur définie par le paramètre `ordre`.  
Retourne une structure arborescente de blocs.

### `draw_block(draw, bloc)`  
Dessine récursivement les blocs sur une image en utilisant la bibliothèque PIL.

### `affiche(nom_im, ordre)`  
Affiche une image découpée selon un niveau de profondeur donné.

### `write_in_file(bloc, file)`  
Écrit les informations de chaque bloc dans un fichier CSV afin de permettre la reconstruction de l’image.

### `save_csv(nom_im, ordre)`  
Génère un fichier CSV contenant la description complète des blocs issus de la découpe de l’image.

### `read_csv(nom_csv)`  
Lit un fichier CSV et reconstruit l’image à partir des informations stockées.

### `main()`  
Point d’entrée du programme.  
Gère les paramètres de la ligne de commande et lance l’affichage de l’image découpée.

---
