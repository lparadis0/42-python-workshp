num = int(input("Scrivi un numero minore di 25: ").strip())

if num > 25:
    print("Error")
else:
    while num <= 25:
        print("Nel ciclo, la mia variabile e'", num)
        num = num + 1