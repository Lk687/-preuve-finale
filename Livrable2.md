# Livrable 2 — Prototype des entrées et sorties
## Projet : Mini-serre intelligente

### 1. Lecture du capteur analogique

**Composant :** Capteur d'humidité du sol.

**Broche utilisée :** A0.

Le capteur est lu à l'aide de la fonction `adc.read()` de MicroPython.

Les valeurs sont affichées dans la console série.

**Résultat :** Le capteur a été testé, mais les lectures obtenues étaient instables. Une calibration et une vérification du branchement sont nécessaires.

### 2. Lecture du capteur numérique

**Composant :** DHT11.

**Broche utilisée :** D2.

Le capteur mesure la température et l'humidité de l'air.

Les données sont récupérées avec les fonctions `temperature()` et `humidity()`.

**Résultat :** Le test a fonctionné. Des températures d'environ 24 °C et une humidité de l'air d'environ 26 à 27 % ont été affichées dans la console.

### 3. Commande de la sortie analogique (PWM)

**Composant :** Module DEL simple Keyestudio.

**Broche utilisée :** D5.

Le programme utilise le PWM pour faire varier progressivement la luminosité de la DEL.

**Résultat :** La DEL augmente et diminue progressivement en luminosité.

### 4. Commande de la sortie numérique

**Composant :** Buzzer Keyestudio.

**Broche utilisée :** D7.

Le programme active et désactive le buzzer avec les commandes `on()` et `off()`.

**Résultat :** Le buzzer sonne pendant une seconde, puis s'arrête pendant une seconde. Le cycle recommence.

### 5. Composant nouveau

**Composant choisi :** Écran LCD 0802A.

L'écran LCD sera utilisé pour afficher les informations de la mini-serre, notamment la température et l'humidité mesurées.

**Documentation :** À compléter après consultation de la documentation technique du modèle.

### 6. Conclusion

Les essais individuels du DHT11, de la DEL commandée par PWM et du buzzer ont fonctionné.

Le capteur d'humidité du sol a été testé, mais ses lectures doivent être stabilisées.

L'intégration de l'écran LCD et du système complet reste à réaliser.

### 7. Dépôt GitHub

https://github.com/Lk687/-preuve-finale/tree/main
