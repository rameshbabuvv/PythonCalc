def call():
    x = int(input())
    print(x)
    o = input()
    print(o)
    if (o == "="):
        print(x)
    if (o == "+"):
        y = int(input())
        print(y)
        print(x + y)
        x = x + y
        call()
    if (o == "-"):
        y = int(input())
        print(y)
        print(x - y)
        x = x - y
        call()
    if (o == "*"):
        y = int(input())
        print(y)
        print(x * y)
        x = x * y
        call()
    if (o == "/"):
        y = int(input())
        print(y)
        print(x / y)
        x = x / y
        call()
call()
