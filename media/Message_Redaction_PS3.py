#This function gathers the input from the user and returns it to be used in the redaction process
def phrase():
    phrase = input("Type a phrase (or quit to exit program): ").lower()
    return phrase

#This function allows the user to input which letters to redact from the phrase, returning the letters to be used in the redaction process
def letters():
    letters = input("\nType a comma-separated list of letters to redact: ").split(",")
    return letters

#This function is the process of redacting the input letters from the phrase, it also counts the amount of times a letter is replaced by an underscore.
def redaction(phrase, letters):
    redact_total = 0

    for letter in letters:
        letter = letter.strip().lower()
        redact_total += phrase.count(letter)
        phrase = phrase.replace(letter, "_")

    return phrase, redact_total

#This function calls the redaction function, and then outputs the results from it.
def output(phrase, letters):
    redacted_phrase, redact_total = redaction(phrase, letters)

    print(f"Number of letters redacted: {redact_total}")
    print(f"Redacted phrase: {redacted_phrase}\n")

#This is the main function that calls to the rest to run the program, a loop is present that allows you to keep entering phrases until "quit" is input into the phrase function.
def main():
    while True:
        phrase_input = phrase()

        if phrase_input == "quit":
            break
        else:
            letters_input = letters()
            output(phrase_input, letters_input)

#Finally, this main call runs the program
main()