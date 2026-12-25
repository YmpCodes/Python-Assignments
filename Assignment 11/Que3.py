def SumDigits(Value):
    sum=0
           
    while(Value > 0):
        digit = Value % 10
        sum = sum+ digit
        Value=Value // 10
    return sum  
                

def main():
    num=input("Enter a number:")
    result = SumDigits(num)

    print("Sum of Digits is:" , result)


if __name__ =="__main__":
    main()