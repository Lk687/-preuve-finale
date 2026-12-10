## Test du scénario complet

Le scénario principal de la serre intelligente a été testé avec l'Arduino Nano ESP32.

Le système utilise deux capteurs :
- Un DHT11 pour mesurer la température et l'humidité de l'air.
- Un capteur analogique pour obtenir une valeur liée à l'humidité du sol.

Deux modes de fonctionnement ont été programmés :

**Mode automatique :**
- Le système lit les capteurs toutes les deux secondes.
- Si la valeur du sol est inférieure à 1200 ou si la température dépasse 30 °C, une alerte est déclenchée.
- La LED s'allume et le buzzer sonne en cas d'alerte.

**Mode manuel :**
- L'utilisateur change de mode avec un bouton-poussoir.
- La LED s'éteint et le buzzer s'arrête.
- Les capteurs continuent de prendre des mesures.

**Résultats :** les deux modes ont été testés et le changement de mode fonctionne avec le bouton.

**Limite connue :** les valeurs du capteur d'humidité du sol sont variables et nécessitent une calibration supplémentaire.
