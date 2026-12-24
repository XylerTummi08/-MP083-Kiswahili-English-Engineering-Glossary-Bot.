
import os
import csv
import difflib
FILENAME = "Glossary.csv"
def load_glossary():
    glossary = {}
    with open("GLOSSARY.CSV",encoding="utf-8-sig") as file:
        for row in csv.reader(file):
            if len(row)<3:
                continue
            english=row[0].strip()
            kiswahili=row[2].strip()
            if english and kiswahili and english.upper()!="ENGLISH":
                glossary[english.lower()]=(english,kiswahili)
                glossary[kiswahili.lower()]=(english,kiswahili)
    print("Words loaded:",len(glossary))
    return glossary
def suggest_word(glossary, word):
    suggestions = difflib.get_close_matches(word.lower(), glossary.keys(), n=5, cutoff=0.6)
    if suggestions:
        print("Did you mean:")
        for suggestion in suggestions:
            english, kiswahili = glossary[suggestion]
            print("-", english, "<->", kiswahili)
    else:
        print("No similar words found.")
def translate(glossary):
    word = input("Enter a word to translate: ").strip()
    if not word:
        print("Please enter a word.")
        return
    result = glossary.get(word.lower())
    if result:
        english, kiswahili = result
        print("TRANSLATION")
        print("English:", english)
        print("Kiswahili:", kiswahili)
    else:
        print("Word not found.")
        suggest_word(glossary, word)
def main():
    print("================================")
    print(" ENGLISH - KISWAHILI TRANSLATOR")
    print("================================")
    glossary = load_glossary()
    if not glossary:
        print("No glossary words loaded.")
        return
    while True:
        print("1. Translate a word")
        print("2. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            translate(glossary)
        elif choice == "2":
            print("Thank you for using the translator!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
