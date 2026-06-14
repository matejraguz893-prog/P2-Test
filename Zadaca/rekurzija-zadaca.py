"""Napisati rekurzivnu funkciju koja kao parametar prima string, a kao rezultat taj string ispisuje sa zada.

"""
def obrni(s):
    if len(s) == 0:
        return ""
    return obrni(s[1:]) + s[0]

tekst = input()

print(obrni(tekst))
