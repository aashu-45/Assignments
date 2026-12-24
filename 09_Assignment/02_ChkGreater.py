def CheakGreater(a,b):
    print("enter first number is :",a)
    print("enter second number is :",b)

    if a > b:
        print(" Greater number is : ",a)
    elif b > a:
        print("Greater number is :", b)
    else:
        print("both are equal :")



def main():
    a=int(input("enter the first number :"))
    b=int(input("enter second number :"))

    CheakGreater(a,b)




if __name__=="__main__":
    main()