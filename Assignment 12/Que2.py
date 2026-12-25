def Factors(value):
    for i in range(1, value+1):
        if(value % i == 0):
            print(i, end=" ")


def main():
    num = int(input("Enter a number: "))
    Factors(num)


if __name__ == "__main__":
    main()