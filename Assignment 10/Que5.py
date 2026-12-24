def OddNumbers(Value):
    i=1
    while(i<=Value):
        print(i,end=" ")
        i=i+2

def main():
    num=int(input("Enter a number:"))
    OddNumbers(num)
    

if __name__ =="__main__":
    main()

