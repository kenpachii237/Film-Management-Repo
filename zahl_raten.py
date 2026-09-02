import random as rd

gesuchte = rd.randint(1, 100)
versuche = 0     # Nach jeden Fehlschlag wird er um 1 erhört
punktzahl = 100     # volle Punktzahl. Nach jeden Fehlschlag -10
is_very_close = 5
is_close = 10
cold = 11
too_cold = 16

while True:
    zahl = int(input("Rate eine Zahl zwischen 1 und 100: "))
    diff = abs(zahl - gesuchte)

    if zahl == gesuchte:
        versuche = versuche + 1

        if punktzahl == 100:
            print()
            print("Wie hast du es geschafft mit nur einem Versuch ?! Du bist ein Weltwunder\n100/100 was ein Genie!")

        if punktzahl >= 80 and punktzahl < 100:
            print()
            print(f"Super!!! Du hast {punktzahl}/100 erreicht")
            print(f"Deine Versuche: {versuche} Versuche")

        if punktzahl >= 70 and punktzahl < 80:
            print()
            print(f"Schön gelöst! Du hast {punktzahl}/100 Punkte erreicht.")
            print(f"Deine Versuche: {versuche} Versuche")

        if punktzahl >= 50 and punktzahl < 70:
            print()
            print(f"Hervorragend! {punktzahl}/100 Punkte!")
            print(f"Deine Versuche: {versuche} Versuche")

        if punktzahl < 50:
            print()
            print(f"Schön! Du hast die Zahl {zahl}, nach {versuche} Versuche erraten")
            print(f"Deine Punktzahl: {punktzahl}")

        break

    if diff <= is_very_close:
        versuche = versuche + 1
        punktzahl = punktzahl - 10
        print("Sehr heißßßßßßßßß")
        print(f"Bleib dran! Dir bleiben noch {10 - versuche} Versuche übrig")
        print()

    if is_very_close < diff <= is_close:
        versuche = versuche + 1
        punktzahl = punktzahl - 10
        print("Heißßß")
        print(f"Gib nicht auf! Dir bleiben noch {10 - versuche} Versuche übrig")
        print()

    if too_cold > diff >= cold:
        versuche = versuche + 1
        punktzahl = punktzahl - 10
        print("Kaaalt")
        print(f"Kämpf!! Dir bleiben noch {10 - versuche} Versuche übrig")
        print()

    if diff >= too_cold:
        versuche = versuche + 1
        punktzahl = punktzahl - 10
        print("Too cold..")
        print(f"Dir bleiben noch {10 - versuche} Versuche übrig")
        print()

    if versuche == 9:
        punktzahl = punktzahl - 20

    if versuche == 10:
        print(f"Game Over...\nDu hast keine Versuche mehr.. Die gesuchte Zahl war : {gesuchte}")
        break
