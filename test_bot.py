import csv
import difflib
with open("glossary.csv", "r", encoding="utf-8") as my_file:
    terms = list(csv.DictReader(my_file))
    def translate(word):
        word=word.strip().lower()
        for row in terms:
            english=row["ENGLISH"].strip()
            kiswahili=row["KISWAHILI"].strip()
            if word==english.lower():
                return"SUCCESS", kiswahili
            if word==kiswahili.lower():
                return"SUCCESS", english
        english_words=[row["ENGLISH"].strip() for row in terms]
        kiswahili_words=[row["KISWAHILI"].strip() for row in terms]
        suggestions=[]
        for column, word in[("ENGLISH", english_words), ("KISWAHILI", kiswahili_words)]:
            closest=difflib.get_close_matches(word, word, n=1, cutoff=0.6)
            for match in closest:
                for row in terms:
                    if row[column].strip().lower()==match.lower():
                        suggestions.append((row, column))
                        break
                    return"NOT FOUND", suggestions
                test_word=input("Enter a word to translate (or 'exit' to quit): ")
                print("ENGINEERING GLOSSARY TESTS")
                while True:
                    word=input("Enter a word to translate (or 'exit' to quit):").strip()
                    if word.lower()=="exit":
                        break
                    status, result=translate(word)
                    print("/nInput:", word)
                    if status=="SUCCESS":
                        print("Translation:", result)
                    elif result:
                        print("Word not found.")
                        print("suggestions:")
                        for i, (row, column) in enumerate(result, start=1):
                            print(f"{i}. {row['ENGLISH']} - {row['KISWAHILI']}")
                        else:
                            print("No similar terms found.")