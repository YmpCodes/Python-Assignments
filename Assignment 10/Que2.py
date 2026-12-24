def Summation(Value):
    i=1
    sum=0
    while(i<=Value):
        sum=sum+i
        i=i+1
    return sum

def main():
    num=int(input("Enter a number:"))
    result=Summation(num)
    
    print("Summation of first" , num ,"Natural numbers is:" ,result)
        
if __name__ =="__main__":
    main()