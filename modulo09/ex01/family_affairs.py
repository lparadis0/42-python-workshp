def find_the_redheads(dic):
    result = []

    for name in dic:
        if dic[name] == "red":
            result.append(name)

    return result


family_dupont = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(family_dupont))