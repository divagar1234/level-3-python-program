print("DIVAGAR COMPUTER MARK")
print("nehrn steet, puduchary")
print("--------------------")
print("bill receipt")
print("--------------------")
item=int(input("Enter the item no:"))
name=input("Enter the particular:")
rate=int(input("Enter the rate:"))
qua=int(input("Enter the qua:"))
total=rate*qua
print("total amount 0 rupees:",total)
if (total>=100000):
    gst=total*10
elif (total>=50000):
    gst=total*5
elif (total>=30000):
    gst=total*3
elif (total>=10000):
    gst=total*2
else:
     gst=total*1
print("gst(good and severce tax",gst)
amount=total+gst
print("amount to be paid:",amount)

         

