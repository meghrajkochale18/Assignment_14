Max = lambda No1, No2 : "Both numbers are equal" if No1 == No2 else (No1 if No1 > No2 else No2)

def main() :
    Value1 = int(input("Enter the first number here : "))    
    Value2 = int(input("Enter the second number here : "))    

    print("The Maximum number is :", Max(Value1, Value2))

if __name__ == "__main__" :
    main()