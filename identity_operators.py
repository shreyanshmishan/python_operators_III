x=5
if (type(x)) is int:
    print("True")
else:
    print("False")
y=5.5
if (type(y)) is not str:
    print("True")
else:
    print("False")
var1=20
var2=20
if (var1 is var2):
    print("var1 and var2 have the same identity")
else:
    print("var1 and var2 dont have the same identity")
var2=30
if(var1 is not var2):
    print("var1 and var2 dont have the same identity")
else:
    print("var1 and var2 have the same identity")