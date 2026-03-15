import sys

if len(sys.argv) != 2:
    print("none")
else:
    text = sys.argv[1]
    count = text.lower().count("z")

    if count == 0:
        print("none")
    else:
        print("z" * count)