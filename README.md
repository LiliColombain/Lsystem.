# Projet L-System : Génération de Plantes

**Auteurs** : Lili et Thedy

---

## Introduction

Ce projet permet de générer des plantes de manière procédurale à l’aide des **L-Systems** (systèmes de Lindenmayer), en utilisant le langage **Python** et la bibliothèque **Turtle** pour la visualisation graphique.
L’objectif est de proposer une interface simple pour explorer différents types de plantes en modifiant les règles de croissance et les paramètres.

---

## Résultat Visuel

![Exemple de plante générée par le L-System](images/L-system.png)

---

## Contenu du Projet

### Fichiers Python

| Fichier                     | Description                                                                 |
|-----------------------------|-----------------------------------------------------------------------------|
| `L-system.py`               | Contient la fonction principale pour générer les plantes avec le L-System.|
| `fractal.py`                | Génère des plantes de type fractal.                                        |
| `bourgeon.py`               | Génère des plantes avec des motifs de bourgeons.                           |
| `plante_aleatoire_fini.py`  | Génère des plantes aléatoires avec un nombre fini de générations.         |

---

## Instructions d’Utilisation

1. **Lancer le programme principal** :
   - Ouvrez le fichier `L-system.py` dans un environnement Python.
   - Exécutez le code et cliquez sur le bouton **"lancer"** qui s’affiche à l’écran pour générer la plante.

2. **Générer un type spécifique de plante** :
   - Ouvrez le fichier correspondant (`fractal.py`, `bourgeon.py`, etc.).
   - Exécutez le code, puis entrez dans la console la commande `lancer(1)` pour générer la plante.
   - Pour modifier le nombre de générations, remplacez `lancer(1)` par `lancer(n)` où `n` est un entier.

---

## Configuration Requise

- **Python 3.x**
- **Bibliothèque Turtle** (installée par défaut avec Python)

---

## Exemple d’Utilisation

```python
# Dans la console, après avoir exécuté le fichier :
lancer(3)  # Génère une plante avec 3 générations
