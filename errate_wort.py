import random as rd

# Datei öffnen, Zeilen einlesen und Zeilenumbrüche (\n) entfernen
with open("wörter.txt", "r", encoding="utf-8") as datei:
    woerter = datei.read().splitlines()


# Das zufällige Wort in einer Variable speichern
zufallswort = rd.choice(woerter)

leben = 10
muster = ["_"] * len(zufallswort)


while leben > 0:
    buchstabe = input('Geben Sie ein Buchstabe ein: ').lower()

    if buchstabe in muster:
        print(f"Du hast den Buchstabe \'{buchstabe}' schon eingegeben")

    if buchstabe in zufallswort.lower() and buchstabe not in muster:
        print('Richtig')

        for index, zeichen in enumerate(zufallswort):
            if zeichen.lower() == buchstabe:
                muster[index] = buchstabe

    if not buchstabe in zufallswort.lower():
        print('Falsch')
        leben -= 1

    print("".join(muster))
    print(f"Verbleibende Leben: {leben}")
    print("-" * 20)

    if not '_' in muster:
        print('Glückwunsch, du hast gewonnen!')
    if leben == 0 and '_' in muster:
        print(f"Leider hast du verloren... Das Wort war : {zufallswort}")
