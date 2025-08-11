print("GOVERNMENT OF TAMIL NADU")
print("electrieity board")
print("--------------------")
print("bill receipt")
print("--------------")
eb=int(input("Enter the eb"))
name=input("Enter the name ")
pu=int(input("Enter the pu"))
cu=int(input("Enter the cu"))
unit=cu-pu
print("unit cunsumed:",unit)
if(unit>=1000):
    amount=unit*10/100
    print("amount to be paid:",amount)
elif(unit>=500):
    amount=unit*5/100
    print("amount to be paid:",amount)
elif(unit>=100):
    amount=unit*2/100
    print("amount to be paid:",amount)
else:
    print("amount to be paid:,nil")
