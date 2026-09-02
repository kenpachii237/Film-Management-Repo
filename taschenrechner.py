zahl1 = float(input("Ihre erste Zahl\n> "))

print("Ihre erste Zahl ist: " + str(zahl1))

operator = input("Möchtest du deine Zahl addieren, subtrahieren, multiplizieren oder dividieren ? (+ ; - ; * ; /)\n> ")
if operator == "+":
    print("Sie wollen ihre Zahl addieren (+)")
elif operator == "-":
    print("Sie wollen ihre Zahl subtrahieren (-)")
elif operator == "*":
    print("Sie wollen ihre Zahl multiplizieren (*)")
elif operator == "/":
    print("Sie wollen ihre Zahl dividieren (/)")
else:
    print("Sie müssen einen von diesen Zeichen eingeben : + ; - ; * ; /\nVersuchen Sie es nochmal")
    print(operator)

zahl2 = float(input("Ihre zweite Zahl\n> "))

print("Ihre zweite Zahl ist: " + str(zahl2))

if operator == "+":
    erg = zahl1 + zahl2
    print(f"{zahl1} + {zahl2} = {erg}")

elif operator == "-":
    erg = zahl1 - zahl2
    print(f"{zahl1} - {zahl2} = {erg}")

elif operator == "*":
    erg = zahl1 * zahl2
    print(f"{zahl1} * {zahl2} = {erg}")

elif operator == "/":
    erg = zahl1 / zahl2
    print(f"{zahl1} / {zahl2} = {erg}")

elif operator == "%":
    erg = zahl1 % zahl2
    print(f"{zahl1} % {zahl2} = {erg}")

elif operator == "**" or "^":
    erg = zahl1 ** zahl2
    print(f"{zahl1} ** {zahl2} = {erg}")
