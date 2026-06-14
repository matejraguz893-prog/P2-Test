"""Koristeći listu imena iz prethodnog zadatka svakom studentu generirati nasumičnu ocjenu od 1 do 5.
Prebrojati u rječnik koliko ima kojih ocjena.
Izračunati postotak prolaznosti. (sve ocjene veće od 1)"""

import random

imena = ["Ana", "Ivan", "Marko", "Iva", "Luka", "Petra", "Sara", "Tomislav"]

ocjene = {}

for ime in imena:
    ocjene[ime] = random.randint(1, 5)

brojac = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}

for ocjena in ocjene.values():
    brojac[ocjena] += 1

prolazni = 0

for ocjena in ocjene.values():
    if ocjena > 1:
        prolazni += 1

postotak = (prolazni / len(imena)) * 100

print(ocjene)
print(brojac)
print(postotak)
