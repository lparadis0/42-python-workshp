numero = int (input ("inserisci un numero:").strip())
if numero < 0:
    print("Questo numero e' negativo.")
elif numero > 0:
    print("Questo numero e' positivo.")
else:
    print("Questo numero e' sia positivo che negativo.")