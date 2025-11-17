age: int
name: str
height: float
is_human: bool

def police_check(age):
    if age > 18:
        result= True
    else:
        result= False
    return result

print(police_check(12))