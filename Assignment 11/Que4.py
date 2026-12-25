def ReverseNumber(Value):
    rev=0
    
    while(Value > 0):
        digit=Value % 10
        rev = rev * 10 + digit
        Value=Value // 10
    return rev


def main():
    num=input("Enter a number:")
    result = ReverseNumber(num)

    print("Reverse Of the given no is :" , result)


if __name__ =="__main__":
    main()