print("enter your score for each subject")
math=int(input("what is your math score"))
ELA=int(input("what is your ELA score"))
science=int(input("what is your science score"))
social_studies=int(input("what is your social studies score"))
art=int(input("what is your art score"))
sum=math+ELA+science+social_studies+art
print("the sum of your score is", sum)
avg=int(sum/5)
print("your average is", avg)
validRange=range(0,101)
if (avg not in validRange):
    print("invalid range")
elif avg in range(91,101):
    print("your grade is A1")
elif avg in range(81,91):
    print("your grade is A2")
elif avg in range(71,81):
    print("your grade is B1")
elif avg in range(61,71):
    print("your grade is B2")
elif avg in range(51,61):
    print("your grade is C1")
elif avg in range(41,51):
    print("your grade is C2")
elif avg in range(31,41):
    print("your grade is D1")
elif avg in range(21,11):
    print("your grade is D2")
else:
    print("your grade is E1")