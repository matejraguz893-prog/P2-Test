"""Funkciju iz prethodne zadaće učitati kao funkciju modula u novi program i pozvati je nakon traženja unosa od korisnika.
"""
def obrni(s):
    if len(s) == 0:
        return ""
    return obrni(s[1:]) + s[0]
