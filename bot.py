import csv
with open("Glossary.csv",encoding="utf-8-sig")as my_file:
    next(my_file)
    terms=list(csv.DictReader(my_file))
    print(len(terms))