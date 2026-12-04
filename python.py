
def askAgain():
    again = input("Nochmal rechnen? (Ja/Nein): ")
    return again

def calc(zahl1, zahl2, mathType):
    if mathType == '-':
        ergebnis = zahl1 - zahl2
    elif mathType == '+':
        ergebnis = zahl1 + zahl2
    elif mathType == '/':
        if zahl2 == 0:
            print("Durch Null kann man nicht teilen!")
            return
        ergebnis = zahl1 / zahl2
    elif mathType == '*':
        ergebnis = zahl1 * zahl2
    else:
        print("Ungültige Eingabe!")
        return
    print("Das Ergebnis ist:", ergebnis)

while True:
    zahl1 = input("Erste Zahl: ")
    zahl2 = input("Zweite Zahl: ")
    mathType = input("Wähle +, -, * oder /: ")
    zahl1 = float(zahl1)
    zahl2 = float(zahl2)
    calc(zahl1, zahl2, mathType)
    again = askAgain()
    if again() == "Nein":
        print("Programm beendet.")
        break
