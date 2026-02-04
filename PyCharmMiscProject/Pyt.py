def call(x):

    o = input()
    if (o == "="):
        print(x)
    if (o == "+"):
        y = int(input())
        print(x + y)
        x = x + y
        call(x)
    if (o == "-"):
        y = int(input())
        print(x - y)
        x = x - y
        call(x)
    if (o == "*"):
        y = int(input())
        print(x * y)
        x = x * y
        call(x)
    if (o == "/"):
        y = int(input())
        print(x / y)
        x = x / y
        call(x)


x = int(input())
call(x)
