Large = lambda No1, No2, No3 : "All three numbers are equal" if No1 == No2 == No3 else (No1 if No1 >= No2 and No1 >= No3 else (No2 if No2 >= No1 and No2 >= No3 else No3))

def main() :
    Value1 = int(input("Enter the first number here : "))    
    Value2 = int(input("Enter the second number here : "))    
    Value3 = int(input("Enter the third number here : "))

    print("The Largest number is :", Large(Value1, Value2, Value3))

if __name__ == "__main__" :
    main()