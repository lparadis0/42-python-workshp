import sys

if len(sys.argv) != 2:
    print("none")
else:
    word = sys.argv[1]
    user = input("Qual era il parametro? ")

    if user == word:
        print("Good job!")
    else:
        print("Nope, sorry...")