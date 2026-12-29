Odd = lambda No : False if No % 2 == 0 else True

def main() :
    value = int(input("Enter a number here : "))

    print("Is the number odd :", Odd(value))

if __name__ == "__main__" :
    main()  