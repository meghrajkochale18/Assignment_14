Even = lambda No : (No % 2 == 0) == True

def main() :
    value = int(input("Enter a number here : "))

    print("Is the number even :", Even(value))

if __name__ == "__main__" :
    main()