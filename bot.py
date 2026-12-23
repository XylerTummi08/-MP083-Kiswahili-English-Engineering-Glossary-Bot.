import csv
import difflib
with open("Glossary.csv",encoding="utf-8-sig")as my_file:
    next(my_file)
    terms=list(csv.DictReader(my_file))
    print(len(terms))
    word=input("English word: ")
    found=False
    for row in terms:
        if row["ENGLISH"].lower()==word.lower():
            print(row["KISWAHILI"])
            found=True
    if not found:
        english=[row["ENGLISH"].lower()for row in terms]
        matches=difflib.get_close_matches(word.lower(), english)
        print("Did you mean:",matches)


