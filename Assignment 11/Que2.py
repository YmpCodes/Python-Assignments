def CountDigits(Value):
    count=0
    i=1
    while(i <= len(Value)):
        count = count+1
        i=i+1
    return count

def main():
    num=input("Enter a number:")
    result=CountDigits(num)

    print("Digit's Count is:" ,result)

if __name__ =="__main__":
    main()