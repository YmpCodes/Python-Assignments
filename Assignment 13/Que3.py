def ChkPerfect(value):
    sum = 0

    for i in range(1, value):
        if(value % i == 0):
            sum = sum + i

    if(sum == value):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


def main():
    num = int(input("Enter a number: "))
    ChkPerfect(num)


if __name__ == "__main__":
    main()