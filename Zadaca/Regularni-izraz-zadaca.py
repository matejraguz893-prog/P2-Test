"""Potrebno napisati regex koji vraca podudaranje ukoliko se unese string koji počinje kao prvo slovo vašeg imena, a završava kao prvo slovo prezimena. String mora sadržavati bar jedan broj između 0 i 5 i razmak.
"""
import re

pattern = r"^I(?=.*[0-5])(?=.*\s).+P$"

tekst = input()

if re.match(pattern, tekst):
    print("Podudaranje")
else:
    print("Nema podudaranja")
