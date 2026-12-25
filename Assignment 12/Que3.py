def Arithmetic(No1, No2):
    print("Addition:", No1 + No2)
    print("Subtraction:", No1 - No2)
    print("Multiplication:", No1 * No2)
    print("Division:", No1 / No2)


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    Arithmetic(num1, num2)


if __name__ == "__main__":
    main()