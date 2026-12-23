import csv
import difflib
with open("Glossary.csv",encoding="utf-8-sig")as my_file:
    next(my_file)
    terms=list(csv.DictReader(my_file))
while True:
    word=input("English or Kiswahili word(for exit):").strip()
    if word.lower()=="exit":
        print("Thank you for using the Engineering glossary bot!")
        break
    if not word:
        print("Please enter a valid word.")
        continue
    found=False
    for row in terms:
        english_word=row["ENGLISH"].strip().lower()
        kiswahili_word=row["KISWAHILI"].strip().lower()
        if english_word==word.lower():
            print("SUCCESS-Translation found.")
            print("Kiswahili:",kiswahili_word)
            found=True
            break
        elif kiswahili_word.lower()==word.lower():
            print("SUCCESS-Translation found.")
            print("English:",english_word)
            found=True
            break
    if not found:
            print("FALSE INPUT-Word not found in the glossary.")
            english_words=[row["ENGLISH"].strip().lower() for row in terms]
            kiswahili_words=[row["KISWAHILI"].strip().lower() for row in terms]
            closest_english=difflib.get_close_matches(word.lower(),english_words,n=1,cutoff=0.6)
            closest_kiswahili=difflib.get_close_matches(word.lower(),kiswahili_words,n=1,cutoff=0.6)
            suggestions=[]
            seen=set()
            for column, matches in[("ENGLISH",closest_english),("KISWAHILI",closest_kiswahili)]:
                for match in matches:
                    for row in terms:
                        if row[column].strip().lower()==match:
                         key=(row["ENGLISH"],row["KISWAHILI"])
                         if key not in seen:
                                suggestions.append((row,column))
                                seen.add(key)
                                break
            if suggestions:
                                print("Did you mean:")
                                for i, (row, column) in enumerate(suggestions, start=1):
                                    print(f"{i}. {row[column]} ({column.title()})")
                                    choice=input("Enter the number of the correct translation or press Enter to skip:").strip()
                                if choice =="":
                                        print("Translation skipped.")
                                elif choice.isdigit():
                                        number=int(choice)
                                        if 1<=number<=len(suggestions):
                                            selected_row, selected_column=suggestions[number-1]
                                            print("SUCCESS-Translation found.")
                                            if selected_column=="ENGLISH":
                                                print("Kiswahili:",selected_row["KISWAHILI"])
                                            else:
                                                print("English:",selected_row["ENGLISH"])
                                        else:
                                            print("Invalid selection. Please try again.")
                                else:
                                    print("No similar words found.")
                                    print("Please check your spelling or try a different word.")
                                    