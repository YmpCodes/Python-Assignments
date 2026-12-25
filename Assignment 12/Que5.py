def DisplayReverse(value):
    for i in range(value, 0, -1):
        print(i, end=" ")


def main():
    num = int(input("Enter a number: "))
    DisplayReverse(num)


if __name__ == "__main__":
    main()