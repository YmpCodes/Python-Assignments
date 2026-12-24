def EvenNumbers(Value):
    i=2
    while(i<=Value):
        print(i,end=" ")
        i=i+2

def main():
    num=int(input("Enter a number:"))
    EvenNumbers(num)
    

if __name__ =="__main__":
    main()