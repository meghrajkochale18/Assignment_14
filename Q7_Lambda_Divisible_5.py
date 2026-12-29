Div = lambda No : True if No % 5 == 0 else False

def main() :
    value = int(input("Enter a number here : "))

    print("Is the number divisible by 5 :", Div(value))

if __name__ == "__main__" :
    main()