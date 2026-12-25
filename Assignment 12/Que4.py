def Display(value):
    for i in range(1, value+1):
        print(i, end=" ")


def main():
    num = int(input("Enter a number: "))
    Display(num)


if __name__ == "__main__":
    main()