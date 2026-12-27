x="5.2"
if (type(x)is int):
    print("true")
else:
    print("false")
x=5.5
if(type(x)is not float):
    print("true")
else:
    print("false")
x=20
y=15
if(x is y):
    print("x and y SAME identity")
else:
    print("x and y NOT same")
y=30
if(x is not y):
    print("x and y have DIFFERENT identity")