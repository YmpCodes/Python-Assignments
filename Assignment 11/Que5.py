def CheckPlaindrome(Value):
    rev=0
    temp= Value
    while(Value > 0):
        digit=Value % 10
        rev = rev * 10 + digit
        Value=Value // 10

    if(temp == rev):
        print("Palindrome")
    else:
        print("Not Palindrome")
               

def main():
    num=input("Enter a number:")
    CheckPlaindrome(num)

if __name__ =="__main__":
    main()