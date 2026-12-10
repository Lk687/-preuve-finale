## Premier test du scénario complet

Le système a été testé avec l'Arduino Nano ESP32 et les composants branchés.

Les résultats obtenus :
- Le capteur DHT11 mesure la température et l'humidité de l'air.
- Le capteur analogique mesure l'humidité du sol.
- Lorsque la valeur du sol est inférieure au seuil de 1200, le programme déclenche une alerte.
- Lorsqu'une alerte est détectée, la LED s'allume et le buzzer sonne.
- Lorsque la valeur dépasse le seuil, le système affiche « Serre en fonctionnement normal ».

**Limite observée :** les valeurs du capteur d'humidité du sol sont parfois instables. Une calibration et une vérification supplémentaires seraient nécessaires.
