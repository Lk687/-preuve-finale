# Livrable 2 – Tests des composants

## 1. Capteur analogique : humidité du sol

Le capteur d'humidité du sol est branché à la broche A0 de l'Arduino Nano ESP32.

J'ai utilisé une lecture analogique avec `ADC` pour obtenir les valeurs du capteur.

**Résultats des tests :**
- À sec, certaines lectures étaient de 0.
- Avec du papier humide autour des deux tiges métalliques, les lectures ont atteint environ 405 à 411.
- Les valeurs variaient beaucoup d'un essai à l'autre.

**Conclusion :** Le capteur réagit à l'humidité, mais ses lectures sont instables. Une calibration serait nécessaire pour obtenir des mesures plus fiables.

## 2. Capteur numérique : température et humidité de l'air

Le capteur DHT11 est branché à la broche D2.

Il permet de mesurer la température et l'humidité de l'air.

**Résultats des tests :**
- Température observée : environ 23 à 25 °C.
- Humidité de l'air observée : environ 20 à 26 %.

**Conclusion :** Le capteur fonctionne et transmet des mesures à la carte ESP32.

## 3. Sortie analogique : LED avec PWM

La LED est branchée à la broche D5.

J'ai utilisé le signal PWM pour contrôler son intensité lumineuse.

**Résultat :** La LED s'allume et son intensité peut être contrôlée par le programme.

## 4. Sortie numérique : buzzer

Le buzzer est branché à la broche D7.

J'ai utilisé une sortie numérique pour l'activer et le désactiver.

**Résultat :** Le buzzer fonctionne et produit un son lorsque le programme l'active.

## 5. Nouveau composant : écran LCD 0802A

J'ai choisi un écran LCD 0802A comme nouveau composant pour le projet.

J'ai consulté sa documentation afin de comprendre son fonctionnement et ses connexions. Cet écran possède deux lignes de huit caractères et des broches de connexion parallèles.

**Limitation :** L'écran n'a pas encore été branché ni testé avec l'ESP32. Il n'est donc pas intégré au prototype final.

## 6. Conclusion

Les tests ont permis de vérifier le fonctionnement du DHT11, de la LED contrôlée par PWM et du buzzer.

Le capteur d'humidité du sol réagit à l'humidité, mais ses mesures sont instables et nécessitent une calibration.

L'écran LCD 0802A a été identifié et sa documentation consultée, mais son intégration reste à faire.
