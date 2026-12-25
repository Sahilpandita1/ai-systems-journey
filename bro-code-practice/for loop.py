import time

my_time = int(input("Please enter the time ins seconds!: "))
    
for value in range(my_time,0,-1):
    seconds =  value % 60
    minutes = int(value/60) % 60
    hours =  int(value/3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("TIMES UP!!!")

rows = int(input("Please enter the rows: "))
columns = int(input("Please enter the columns: "))
symbol = input("Please enter the symbol: ")

for x in range(rows):
    for y in range(columns):
        print(symbol, end = " ")
    print()

