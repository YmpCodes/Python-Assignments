def ChkVowel(ch):
    if(ch in "aeiouAEIOU"):
        print("Vowel")
    else:
        print("Consonant")


def main():
    ch = input("Enter a character: ")
    ChkVowel(ch)


if __name__ == "__main__":
    main()