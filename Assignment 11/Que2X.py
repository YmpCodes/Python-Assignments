def CountDigits(Value):
    count=0
    while(Value>0):
        count = count+1
        Value =Value // 10

    return count

def main():
    num=int(input("Enter a number:"))
    result=CountDigits(num)

    print("Digit's Count is:" ,result)

if __name__ =="__main__":
    main()