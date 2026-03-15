def famous_births(dic):

    people = sorted(dic.values(), key=lambda x: x["date_of_birth"])

    for person in people:
        print(person["name"], "e una grande scienziata, nata nel", person["date_of_birth"])


scientists = {
    "ada": {"name": "Ada Lovelace", "date_of_birth": "1815"},
    "cecilia": {"name": "Cecilia Payne", "date_of_birth": "1900"},
    "lise": {"name": "Lise Meitner", "date_of_birth": "1878"},
    "grace": {"name": "Grace Hopper", "date_of_birth": "1906"}
}

famous_births(scientists)