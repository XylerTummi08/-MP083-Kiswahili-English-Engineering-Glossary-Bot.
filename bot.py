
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
def add_term(glossary):
    english=input("Enter English term:").strip()
    kiswahili=input("Enter Kiswahili translation:").strip()
    if not english or not kiswahili:
        print("Both fields are required.")
        return
    if english.lower() in glossary or kiswahili.lower() in glossary:
        print("One or both terms already exist.")
    with open("Glossary.csv","a",encoding="utf-8-sig",newline="") as file:
        writer=csv.writer(file)
        writer.writerow([english,kiswahili])
        glossary[english.lower()]=(english,kiswahili)
        glossary[kiswahili.lower()]=(english,kiswahili)
        print("New engineering term saved successfully!")
def search_glossary(glossary):
    search_word=input("Enter engineering term to search:").strip().lower()
    if not search_word:
        print("Please enter a search word.")
        return
    results=[]
    if results:
        print("==========SEARCH RESULTS==========")
        for english, kiswahili in results:
            print("English:",english)
            print("Kiswahili:",kiswahili)
            print("---------------------------------------------------")
        else: 
            print("No matching engineering terms found.")
def view_all_terms(glossary):
    print("==========COMPLETE ENGINEERING GLOSSARY==========")
    terms=sorted(set(glossary.values()))
    for number, (english,kiswahili) in enumerate(terms,start=1):
        print(f"{number}.English:{english}")
        print(f"Kiswahili:{kiswahili}")
        print("--------------------")
    print("Total terms:",len(terms))
def export_glossary(glossary):
    terms=sorted(set(glossary.values()))
    with open("Engineering_Glossary.txt","w", encoding="utf-8")as file:
        file.write("KISWAHILI-ENGLISH ENGINEERING GLOSSARY\n")
        file.write("="*55+"\n\n")
        for number,(english,kiswahili)in enumerate(terms,start=1):
            file.write(f"{number}.English:{english}\n")
            file.write(f" Kiswahili:{kiswahili}\n")
        file.write("-"*45+ "\n")
        file.write(f"Total terms:{len(terms)}\n")
    print("Glossary exported successfully!")
    print("File: Engineering_Glossary.txt")              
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
        save_unknown_word(word)
        suggest_word(glossary, word)
def save_unknown_word(word):
    file_exists=os.path.exists("Unknown_Words.csv")
    with open("Unknown_Words.csv","a",newline="",encoding="utf-8") as file:
     writer=csv.writer(file)
     if not file_exists:
         writer.writerow(["WORD"])
     writer.writerow([word])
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
        print("2. Add a new engineering term")
        print("3. Search glossary")
        print("4. View all glossary terms")
        print("5. Export Glossary")
        print("6. Exit")
        choice = input("Choose an option: ").strip()
        if choice =="1":
            translate(glossary)
        elif choice=="2":
            add_term(glossary)
        elif choice=="3":
            term=input("Enter engineering term to search:").strip().lower()
            found=False
            for english, kiswahili in set(glossary.values()):
               if term in english.lower() or term in kiswahili.lower():
                   print(english,"-",kiswahili)
                   found=True
            if not found:
                print("No matching terms found.")
        elif choice=="4":
            view_all_terms(glossary)
        elif choice=="5":
            export_glossary(glossary)
        elif choice == "6":
            print("Thank you for using the translator!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
