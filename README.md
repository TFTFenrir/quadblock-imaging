# QuadBlock Imaging  
Projet de Ismael KOUBAA 

## Projet

### Objectifs

- Utiliser la récursivité pour représenter des images sous forme de blocs hiérarchiques  
- Mettre en pratique plusieurs notions de l’UE d’Algorithmique et de Programmation  
- Rendre compte du travail réalisé sous forme logicielle et documentaire  

---

## Description

Ce projet consiste à concevoir un programme capable de découper récursivement une image bitmap en blocs quadrants.  
Chaque bloc est soit uniforme, soit composé de quatre sous-blocs représentant des portions plus fines de l’image.

Un bloc est considéré comme uniforme lorsque la distance entre les couleurs moyennes de ses sous-blocs est inférieure à un seuil défini.  
La structure obtenue est arborescente et permet à la fois l’affichage de l’image découpée, son exportation dans un fichier CSV et sa reconstruction ultérieure.

---

## Tâches réalisées

- Création d’une fonction récursive de découpe d’image  
- Implémentation de la classe `Bloc`, représentant une portion d’image uniforme ou non uniforme  
- Développement de la fonction de calcul de moyenne des couleurs  
- Développement de la fonction de comparaison de couleurs par distance euclidienne  
- Conversion d’une image bitmap en structure de blocs et opération inverse  
- Sauvegarde et lecture de la structure dans un fichier CSV  
- Affichage graphique du rendu final à l’aide de la bibliothèque PIL  

---

## Organisation du projet

```
QuadBlock-Imaging/
│
├── main.py           # Programme principal
├── README.md        # Documentation du projet
├── images/          # Images de test
├── exports/         # Fichiers CSV générés
└── requirements.txt
```

---

## Fonctionnalités principales

### moyennes_couleurs(image, top_left, bottom_right)  
Cette fonction calcule la moyenne des composantes RVB des pixels contenus dans une zone délimitée par deux coordonnées.

### couleur_proche(couleur1, couleur2)  
Compare deux couleurs et renvoie un booléen selon que leur distance euclidienne dans l’espace RVB est inférieure à un seuil donné.

### Classe Bloc  
Représente un bloc de l’image défini par ses coordonnées, sa couleur moyenne et ses éventuels sous-blocs.  
La méthode `uniform()` permet de déterminer si le bloc est uniforme ou s’il doit être subdivisé.

### diviseur_de_bloc(bloc)  
Découpe un bloc en quatre sous-blocs de dimensions égales.

### couleur_four_bloc(bloc_pere)  
Calcule la couleur moyenne des quatre sous-blocs d’un bloc parent.

### decoupe_image(image, ordre)  
Fonction récursive qui construit la structure arborescente de blocs jusqu’à une profondeur définie par le paramètre `ordre`.

### draw_block(draw, bloc)  
Dessine récursivement les blocs sur une image à partir de leur représentation hiérarchique.

### save_csv(nom_im, ordre)  
Enregistre la structure de blocs d’une image découpée dans un fichier CSV.

### read_csv(nom_csv)  
Reconstruit et affiche une image à partir d’un fichier CSV contenant la description des blocs.

---

## Installation

Le projet nécessite Python 3 et la bibliothèque Pillow.

```bash
pip install pillow
```

---

## Utilisation

### Affichage d’une image découpée

```bash
python main.py image.png 3
```

- `image.png` : image à traiter  
- `3` : profondeur de découpe récursive  

### Sauvegarde en CSV

Dans le code Python :

```python
save_csv("image.png", 3)
```

### Reconstruction depuis un CSV

```python
read_csv("image.csv")
```

---
