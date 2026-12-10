# Épreuve finale 420-314 — Mini-serre intelligente

## 1. Description du problème et de la fonction du prototype

Le projet consiste à concevoir une mini-serre intelligente à l'aide d'une carte Arduino Nano ESP32 programmée en MicroPython.

Le problème choisi est le manque de surveillance des conditions environnementales nécessaires à la croissance d'une plante.

Le système utilise différents capteurs pour mesurer les conditions de son environnement, notamment l'humidité du sol, la température et l'humidité de l'air.

Selon les valeurs mesurées, le système pourra commander automatiquement son éclairage et signaler les situations anormales à l'aide d'un avertisseur sonore.

L'objectif est de créer un système autonome, interactif et capable de réagir aux changements de son environnement.

## 2. Diagramme fonctionnel

```text
             ENTRÉES
                 |
       +---------+---------+
       |                   |
       v                   v
 Capteur humidité      Capteur DHT11
     du sol          Température et humidité
       |                   |
       +---------+---------+
                 |
                 v
       +-------------------+
       | Arduino Nano ESP32|
       |                   |
       | Lecture des       |
       | capteurs          |
       | Interprétation    |
       | des données       |
       | Gestion des modes|
       +-------------------+
                 |
                 v
              SORTIES
                 |
       +---------+---------+
       |         |         |
       v         v         v
      DEL      Buzzer     LCD
      PWM      sonore    0802A
       |         |         |
       +---------+---------+
                 |
                 v
       Affichage et réaction
       du système
```

## 3. Liste préliminaire des composants

| Composant | Utilité |
|---|---|
| Arduino Nano ESP32 | Contrôle du système |
| Capteur d'humidité du sol | Mesurer l'humidité du sol |
| Capteur DHT11 | Mesurer la température et l'humidité de l'air |
| Module DEL simple | Contrôler l'éclairage avec PWM |
| Buzzer Keyestudio | Signaler une situation anormale |
| Écran LCD 0802A | Afficher les informations du système |
| Fils Dupont | Effectuer les branchements |

## 4. Attribution des broches

| Composant | Broche |
|---|---|
| Capteur d'humidité du sol | A0 |
| Capteur DHT11 | D2 |
| Module DEL simple | D5 |
| Buzzer Keyestudio | D7 |
| Écran LCD 0802A | À déterminer |

Les broches des capteurs et des sorties testées ont été utilisées lors des essais individuels. Le branchement de l'écran LCD sera déterminé lors de son intégration.

## 5. Répartition du travail

Le projet est réalisé individuellement.

**Responsabilités de l'étudiant :**
- Programmation et lecture des capteurs.
- Interprétation des données.
- Programmation des sorties.
- Gestion des modes de fonctionnement.
- Intégration des composants.
- Tests et corrections.
- Documentation et préparation de la démonstration.

## 6. Précision sur l'écran LCD 0802A

L'écran LCD 0802A a été choisi comme nouveau composant pour le projet. Sa documentation a été consultée afin de comprendre son fonctionnement et ses connexions.

Cependant, l'écran n'a pas été branché ni testé avec l'Arduino Nano ESP32. Il n'est donc pas intégré au prototype final. Les informations du système sont actuellement affichées dans la console série de l'ordinateur.

## 7. Dépôt GitHub

Lien du dépôt :

https://github.com/Lk687/-preuve-finale/tree/main
