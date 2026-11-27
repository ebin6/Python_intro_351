def is_even(num):
    if num%2==0:
        return True
    else:
        return False
    

def add(*args):
    total=0
    for k in args:
        total+=k
    return total