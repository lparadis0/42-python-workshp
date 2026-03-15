def array_of_names(dic):
    result = []

    for name in dic:
        full = name.capitalize() + " " + dic[name].capitalize()
        result.append(full)

    return result


persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_of_names(persons))