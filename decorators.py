def my_dec(fun):
    def wrapper(a,b):
        if b>0:
            fun(a,b)
        else:
            print("Denominator should be greater than zero")
    return wrapper


def divide(a,b):
    print(a/b)


f=my_dec(divide)
f(34,0)