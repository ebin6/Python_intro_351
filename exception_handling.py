try:
    a=10
    b="67"
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")
except TypeError:
    print("Unsupported type")
except:
    print("Error")
else:
    print("No exceptions occurred")
finally:
    print("Program completed")