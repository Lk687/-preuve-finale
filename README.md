# -preuve-finale

# 🌱 Serre intelligente

## 1. Description du projet

Ce projet consiste à créer une mini-serre intelligente avec une carte Arduino Nano ESP32 et MicroPython.

Le système surveille la température, l'humidité de l'air et une valeur liée à l'humidité du sol. Il peut déclencher une alerte lumineuse et sonore lorsque certaines conditions sont détectées.

L'utilisateur peut également passer du mode automatique au mode manuel à l'aide d'un bouton-poussoir.

## 2. Objectifs

- Mesurer la température et l'humidité de l'air.
- Mesurer une valeur analogique liée à l'humidité du sol.
- Détecter des conditions nécessitant une alerte.
- Contrôler une LED et un buzzer.
- Permettre à l'utilisateur de changer de mode.

## 3. Matériel utilisé

- Arduino Nano ESP32
- Capteur DHT11
- Capteur analogique d'humidité du sol
- Module LED
- Module buzzer
- Bouton-poussoir
- Breadboard
- Fils de connexion
- Écran LCD 0802A identifié pour une intégration éventuelle (non intégré au prototype testé)

## 4. Branchement des composants

| Composant | Broche ESP32 |
|---|---|
| Capteur d'humidité du sol (S) | A0 |
| DHT11 (S) | D2 |
| LED (S) | D5 |
| Buzzer (S) | D7 |
| Bouton (S) | D3 |

Les broches V des modules sont reliées au 3V3 et les broches G au GND.

## 5. Modes de fonctionnement

### Mode automatique

- Les capteurs sont lus toutes les deux secondes.
- Le programme compare les mesures aux seuils définis.
- Si la valeur du sol est inférieure à 1200 ou si la température dépasse 30 °C, une alerte est déclenchée.
- La LED s'allume et le buzzer sonne.

### Mode manuel

- L'utilisateur appuie sur le bouton pour passer en mode manuel.
- La LED s'éteint.
- Le buzzer s'arrête.
- Les capteurs continuent de prendre des mesures.

Un nouvel appui permet de revenir au mode automatique.

## 6. Seuils utilisés

- Humidité du sol : 1200 (valeur analogique).
- Température : 30 °C.

Ces seuils sont provisoires et doivent être ajustés après une calibration des capteurs.

## 7. Installation et démarrage

1. Installer MicroPython sur la carte Arduino Nano ESP32.
2. Installer Visual Studio Code et l'extension Pymakr.
3. Connecter la carte à l'ordinateur avec un câble USB.
4. Ouvrir le dossier du projet dans Visual Studio Code.
5. Vérifier les branchements des composants.
6. Téléverser le fichier `main.py` sur la carte avec Pymakr.
7. Redémarrer la carte.
8. Ouvrir la console série pour observer les résultats.

Le programme principal se trouve dans `main.py`.

## 8. Limites connues

- Les valeurs du capteur d'humidité du sol sont parfois instables.
- Une calibration du capteur de sol est nécessaire.
- L'écran LCD 0802A a été identifié, mais son branchement et son intégration n'ont pas été réalisés dans le prototype testé.
- Le système utilise des seuils provisoires.

## 9. Réalisation

**Auteur :** Lord Kabena

**Cours :** 420-314

**Projet :** Épreuve finale – Serre intelligente

**Technologie :** MicroPython et Arduino Nano ESP32

## 10. Utilisation de l'intelligence artificielle

ChatGPT a été utilisé comme outil d'aide pour comprendre certaines erreurs, corriger du code MicroPython, préparer les tests et structurer la documentation du projet. Les branchements et les tests du prototype ont été réalisés par l'étudiant.

## 11. Dépôt GitHub

[Consulter le dépôt du projet](https://github.com/Lk687/-preuve-finale/tree/main)

## 12. Vidéo de démonstration
https://drive.google.com/file/d/1rEu6I2sSYjgwaeLennQf1B7kkDYn0NwZ/view?usp=sharing
