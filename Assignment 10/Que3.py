def Factorial(Value):
    fact=1
    if Value<0:
        print("Factorial does not exist for negative numbers")
    elif Value==0:
        print("The factorial of 0 is 1")
    else:
        for i in range(1,Value+1):
            fact = fact*i
        return fact

def main():
    num=int(input("Enter a number:"))
    result=Factorial(num)
    print("Factorial of num is" ,result)

    
if __name__ =="__main__":
    main()