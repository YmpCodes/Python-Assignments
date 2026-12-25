def Binary(value):
    bin = 0
    i = 1

    while(value > 0):
        digit = value % 2
        bin = bin + digit * i
        value = value // 2
        i = i * 10

    return bin


def main():
    num = int(input("Enter a number: "))
    result = Binary(num)

    print("Binary equivalent is:", result)


if __name__ == "__main__":
    main()