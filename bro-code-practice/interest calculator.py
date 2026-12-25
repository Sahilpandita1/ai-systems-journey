principal=0
time=0
rate=0

while True:
    principal = float(input("Please enter principal amount: "))
    if principal <0:
        print("Principal amount  can't be less than or equal to zero!")
    else:
        break

while True:
    rate = float(input("Please enter rate of interest: "))
    if rate <0:
        print("Rate of Interest can't be less than or equal to zero!")
    else:
        break

while True:
    time = int(input("Please enter time frame : "))
    if time <0:
        print("Time can't be less than or equal to zero!")
    else:
        break
        
print(f"{time} years")
print(f"${principal}")
print(f"{time} years")

total = principal * pow(( 1 + rate/100 ), time)

print(f"${principal} dolars  after {time} years with {rate} percent ROI  will become ${total}")