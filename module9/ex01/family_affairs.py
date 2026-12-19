#!/usr/bin/env py

def find_the_redheads(family):
    redheads = filter(lambda person: family[person] == "red", family.keys())
    return list(redheads)


dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))
