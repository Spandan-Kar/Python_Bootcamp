def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b

def calculate(calc_function,a,b):
    return calc_function(a,b)

result = calculate(multiply,69,71)
print(result)