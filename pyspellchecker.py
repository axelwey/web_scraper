from spellchecker import SpellChecker

spell=SpellChecker()
antwoord="begin"
while antwoord!="":
    antwoord=input("Geef een woord in het engels: ")
    if antwoord in spell:
        print("Correct!")
    else:
        print(f"Bedoelde je mischien: {spell.correction(antwoord)}")
