p=int(input("enter principle amount: "))
r=float(input("enter rate of intrest: "))
t=float(input("enter time: "))
a=p*(1+r/100)**t
compound_intrest=a-p
print("compound intrest is : ",compound_intrest)