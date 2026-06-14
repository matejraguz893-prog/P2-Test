"""Napisati regex za provjeru validnosti unosa e-maila. E-Mail mora biti formata ime.prezime@fpmoz.sum.ba
Nakon toga napisati regex za provjeru eduId koji mora biti formata ime.prezimeX@sum.ba 
X predstavlja bilo koji broj (moze ici u beskonacnost), a taj broj ne mora postojati (može biti samo ime.prezime@sum.ba).
Od korisnika zatražiti unos maila i eduid te ispisati uspješnost.

Istražiti greedy i non-greedy quantifiers."""
import re

email_pattern = r"^[a-zA-Z]+\.[a-zA-Z]+@fpmoz\.sum\.ba$"
eduid_pattern = r"^[a-zA-Z]+\.[a-zA-Z]+[0-9]*@sum\.ba$"

email = input("Unesi email: ")
eduid = input("Unesi eduID: ")

if re.match(email_pattern, email):
    print("Email ispravan")
else:
    print("Email nije ispravan")

if re.match(eduid_pattern, eduid):
    print("eduID ispravan")
else:
    print("eduID nije ispravan")
