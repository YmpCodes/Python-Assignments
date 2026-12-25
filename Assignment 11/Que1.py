def CheckPrime(Value):
    for i in range(2,Value):
        if(Value % i == 0):
            print("Not a Prime no")
        else:
            print("Prime no")

def main():
    num=int(input("Enter a number:"))
    CheckPrime(num)

if __name__ =="__main__":
    main()