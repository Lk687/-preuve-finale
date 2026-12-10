from machine import Pin, ADC, PWM
import dht
from time import ticks_ms, ticks_diff

# =========================
# 1. INITIALISATION
# =========================

# Capteurs
capteur_air = dht.DHT11(Pin("D2"))

capteur_sol = ADC(Pin("A0"))
capteur_sol.atten(ADC.ATTN_11DB)

# Sorties
led = PWM(Pin("D5"), freq=1000)
buzzer = Pin("D7", Pin.OUT)

# Bouton
bouton = Pin("D3", Pin.IN)

# Seuils
SEUIL_SOL = 1200
SEUIL_TEMPERATURE = 30

# Modes
mode = 0  # 0 = automatique, 1 = manuel

# =========================
# 2. DETECTION DU BOUTON
# =========================

etat_brut_precedent = bouton.value()
etat_stable = etat_brut_precedent
changement_etat = ticks_ms()

# =========================
# 3. VARIABLES DES CAPTEURS
# =========================

derniere_lecture = ticks_ms()

temperature = 0
humidite_air = 0
humidite_sol = 0
alerte = False

print("Serre intelligente demarree")
print("Mode : AUTOMATIQUE")

# =========================
# 4. BOUCLE PRINCIPALE
# =========================

while True:

    maintenant = ticks_ms()

    # -------------------------
    # Detection stable du bouton
    # -------------------------

    etat_brut = bouton.value()

    if etat_brut != etat_brut_precedent:
        etat_brut_precedent = etat_brut
        changement_etat = maintenant

    if ticks_diff(maintenant, changement_etat) >= 50:

        if etat_brut != etat_stable:
            etat_stable = etat_brut

            if etat_stable == 0:
                mode = 1 - mode

                if mode == 0:
                    print("Mode : AUTOMATIQUE")
                else:
                    print("Mode : MANUEL")

    # -------------------------
    # Lecture des capteurs
    # Toutes les 2 secondes
    # -------------------------

    if ticks_diff(maintenant, derniere_lecture) >= 2000:

        derniere_lecture = maintenant

        try:
            capteur_air.measure()

            temperature = capteur_air.temperature()
            humidite_air = capteur_air.humidity()
            humidite_sol = capteur_sol.read()

            alerte = (
                humidite_sol < SEUIL_SOL
                or temperature > SEUIL_TEMPERATURE
            )

            print("----------------------")
            print("Temperature :", temperature, "C")
            print("Humidite air :", humidite_air, "%")
            print("Humidite sol :", humidite_sol)

            if alerte:
                print("ALERTE : conditions a verifier")
            else:
                print("Serre en fonctionnement normal")

        except OSError:
            print("Erreur de lecture d'un capteur")
            alerte = False

    # -------------------------
    # MODE AUTOMATIQUE
    # -------------------------

    if mode == 0:

        if alerte:
            led.duty_u16(65535)
            buzzer.on()

        else:
            led.duty_u16(20000)
            buzzer.off()

    # -------------------------
    # MODE MANUEL
    # -------------------------

    else:
        led.duty_u16(0)
        buzzer.off()
