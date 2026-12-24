def CheckDivisible(Value):
    if ((Value % 3 == 0) and (Value % 5 == 0)) :
        print(Value,"is divisible by 3 & 5")
    else:
        print(Value,"is not divisible by 3 & 5")
        

def main():
    num=int(input("Enter Your number:"))
    CheckDivisible(num)

if __name__=="__main__":
    main()