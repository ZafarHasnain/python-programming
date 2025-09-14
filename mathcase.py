x = int(input("Enter the value of x: "))

match x:
    case 0:
        print("Case is zero")
    case 2:
        print("Case is 2")
    case _ if x != 80:
        print(x, "x is not 80")
    case _ if x != 90:
        print(x, "x is not 90")
    case _:
        print(x)
