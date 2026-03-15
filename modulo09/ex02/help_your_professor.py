def average(dic):
    total = 0
    count = 0

    for student in dic:
        total += dic[student]
        count += 1

    return total / count


classe_3B = {
    "marine": 18,
    "jean": 15,
    "coline": 8,
    "luc": 9
}

classe_3C = {
    "quentin": 17,
    "julie": 15,
    "marc": 8,
    "stephanie": 13
}

print("Media per la classe 3B:", average(classe_3B))
print("Media per la classe 3C:", average(classe_3C))