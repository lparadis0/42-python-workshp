num1 = int (input("Inserisci il primo numero: ").strip())
num2 = int (input("Inserisci il secondo numero: ").strip())

result = num1 * num2
if result > 0:
    print("Il risultato e' positivo.")
elif result < 0:
    print("Il risultato e' negativo.")
else:
    print("Il risultato e' sia positivo che negativo.")

print(result)