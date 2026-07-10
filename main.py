from pprint import pprint
import csv
import re
from collections import defaultdict

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

pprint(contacts_list)

pattern = re.compile(
    r"(\+7|8)\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(?:\s*\(?(?:доб\.?|ext\.?)\s*(\d{4})\)?)?"
)

normalized_contacts = []

for contact in contacts_list[1:]:
    contact = contact + [""] * (7 - len(contact))

    fio = " ".join(contact[:3]).split()
    lastname, firstname, surname = (fio + ["", "", ""])[:3]

    organization = contact[3]
    position = contact[4]
    phone = contact[5]
    email = contact[6]

    phone_match = pattern.search(phone)
    if phone_match:
        phone = f"+7({phone_match.group(2)}){phone_match.group(3)}-{phone_match.group(4)}-{phone_match.group(5)}"
        if phone_match.group(6):
            phone += f" доб.{phone_match.group(6)}"

    normalized_contacts.append([lastname, firstname, surname, organization, position, phone, email])

merged = {}
for contact in normalized_contacts:
    key = (contact[0], contact[1])
    if key not in merged:
        merged[key] = contact
    else:
        for i in range(7):
            if not merged[key][i]:
                merged[key][i] = contact[i]

contacts_list = [contacts_list[0]] + list(merged.values())

with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=",")
    datawriter.writerows(contacts_list)