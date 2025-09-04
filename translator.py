import os


def to_pig_latin(word):
    vowels = 'aeiouAEIOU'
    if word[0] in vowels:
        return word + 'way'
    else:
        for i, letter in enumerate(word):
            if letter in vowels:
                return word[i:] + word[:i] + 'ay'
        return word + 'ay'


def translate_text(text):
    words = text.split()
    translated = []

    for word in words:
        prefix, suffix = '', ''
        while word and not word[0].isalpha():
            prefix += word[0]
            word = word[1:]
        while word and not word[-1].isalpha():
            suffix = word[-1] + suffix
            word = word[:-1]
        if word:
            pig_word = to_pig_latin(word)
            translated.append(prefix + pig_word + suffix)
        else:
            translated.append(prefix + suffix)

    return ' '.join(translated)


def main():
    print("This is a Pig Latin Translator")
    choice = input(
        "To translate select (1) for a sentence or select (2) for a file. Enter either 1 or 2: ")

    if choice == '1':
        sentence = input("Enter your sentence: ")
        print("\nTranslated Sentence:")
        print(translate_text(sentence))

    elif choice == '2':
        file_path = input("Enter the path to the file: ")
        if not os.path.isfile(file_path):
            print("File not found!")
            return

        with open(file_path, 'r') as f:
            content = f.read()

        translated = translate_text(content)
        with open(file_path, 'w') as f:
            f.write(translated)

        print("\nFile successfuly translated!")
    else:
        print("Error. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
