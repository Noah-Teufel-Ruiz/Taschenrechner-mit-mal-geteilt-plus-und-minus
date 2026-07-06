erste_zahl = float(input("Was ist die erste Zahl? "))

zweite_zahl = float(input("Was ist die zweite Zahl? "))

rechenzeichen = input("Was ist das Rechenzeichen?(+,-,*,/)")


if rechenzeichen == "+":
    ergebnis = erste_zahl + zweite_zahl
    print(f"Das Ergebnis ist: {ergebnis}")

elif rechenzeichen == "-":
    ergebnis = erste_zahl - zweite_zahl
    print(f"Das Ergebnis ist: {ergebnis}")

elif rechenzeichen == "*":
    ergebnis = erste_zahl * zweite_zahl
    print(f"Das Ergebnis ist: {ergebnis}")

elif rechenzeichen == "/":
    ergebnis = erste_zahl / zweite_zahl
    print(f"Das Ergebnis ist: {ergebnis}")

else:
    print("Das Rechenzeichen ist ungültig. Bitte verwenden Sie +, -, * oder /.")

