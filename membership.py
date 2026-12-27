print("Enter Marks obatined in 3 subjects:")
markOne=int(input())
markTwo=int(input())
markThree=int(input())
tot=markOne+markTwo+markThree
avg=int(tot/3)
print("average",avg)
validRange=range(0,101)
if avg not in validRange:
    print("Invalid Input!")
elif avg in range(91,101):
    print("Your garde is A1")
elif avg in range(81,91):
    print("Your Grade is A2")
elif avg in range(7,81):
    print("Your Grade is A3")