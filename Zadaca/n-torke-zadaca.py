"""Iz podataka učitanih u prethodnom primjeru sortirati listu po prezimenima.

Napraviti novi rječnik gdje će se po bodovnom rangu upisivati broj ostvarenih ocjena. 

Nedovoljan
0-49%

Dovoljan
50-65%

Dobar
65-80%

Vrlodobar
80-90%

Izvrstan
90-100%



"""

studenti = [("Ivic", 72), ("Peric", 55), ("Anic", 91), ("Basic", 40), ("Maric", 88)]

studenti.sort(key=lambda x: x[0])

rangovi = {
    "Nedovoljan": 0,
    "Dovoljan": 0,
    "Dobar": 0,
    "Vrlodobar": 0,
    "Izvrstan": 0
}

for ime, bodovi in studenti:
    if bodovi < 50:
        rangovi["Nedovoljan"] += 1
    elif bodovi < 65:
        rangovi["Dovoljan"] += 1
    elif bodovi < 80:
        rangovi["Dobar"] += 1
    elif bodovi < 90:
        rangovi["Vrlodobar"] += 1
    else:
        rangovi["Izvrstan"] += 1

print(studenti)
print(rangovi)
