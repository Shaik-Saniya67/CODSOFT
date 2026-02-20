def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return("Error")
    else:
        return a/b
while True:
    print ("._.Calculator._.")
    print("1.Adition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Divison")
    choice=int(input("Enter your choice(1-4):"))
    val1=int(input("Enter a number:"))
    val2=int(input("Enter another number:"))
    if choice==1:
       print(f"Addition of {val1} and {val2}:", add(val1,val2))
    elif choice==2:
       print(f"Subtraction of {val1} and {val2}:",sub(val1,val2))
    elif choice==3:
       print(f"Multipication of {val1} and {val2}:",mul(val1,val2))
    elif choice==4:
       print(f"Division of {val1} and {val2}:",div(val1,val2))
    else:
       print("Invalid Choice")
    
