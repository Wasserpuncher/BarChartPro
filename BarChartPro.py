import math
import matplotlib.pyplot as plt

# Funktion zur Erstellung eines benutzerdefinierten Balkendiagramms
def create_bar_chart():
    data = []
    labels = []

    while True:
        try:
            num_bars = int(input("Gib die Anzahl der Balken ein: "))
            if num_bars > 0:
                break
        except ValueError:
            pass
        print("Bitte eine positive ganze Zahl eingeben.")

    for i in range(num_bars):
        label = input(f"Gib die Bezeichnung für Balken {i + 1} ein: ")
        while True:
            try:
                value = float(input(f"Gib den Wert für Balken {i + 1} ein: "))
                if math.isfinite(value):
                    break
            except ValueError:
                pass
            print("Bitte eine endliche Zahl eingeben.")
        data.append(value)
        labels.append(label)

    plt.bar(labels, data)
    plt.xlabel("Bezeichnung")
    plt.ylabel("Wert")
    plt.title("Benutzerdefiniertes Balkendiagramm")
    plt.show()

# Hauptprogramm
if __name__ == "__main__":
    print("Willkommen zu einem Balkendiagramm-Generator!")

    create_bar_chart()
