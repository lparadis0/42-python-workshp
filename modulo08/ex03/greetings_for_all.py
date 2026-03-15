def greetings(name="Nobile straniero"):
    if not isinstance(name, str):
        print("Errore! Non è un nome.")
    else:
        print("Ciao,", name + ".")

greetings("Alexandra")
greetings("Wil")
greetings()
greetings(42)