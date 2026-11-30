def Add():
    No1 = int(input("Enter 1st number: "))
    No2 = int(input("Enter 2nd number: "))
    No3 = No1 + No2    
    print("Addtion is", No3)

def mult():
    No1 = int(input("Enter 1st number: "))
    No2 = int(input("Enter 2nd number: "))
    No3 = No1 * No2
    print("multiplication of above two numbers: ", No3)

def Sub():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    No3 = No1 - No2
    print("Substaction of two number is: ", No3)
    
def main():
    Add()
    Sub()
    mult()

if __name__ == "__main__":
    
    main()