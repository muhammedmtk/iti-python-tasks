val = []
for i in range(1,6):
    
    num = input("Enter number: ")
    while not num.isdigit():
        num=input("enter a valid number")
        num = int(num)
    val.append(num)
    
#sorted
val.sort()
print("Sorted list (ascending):", val)

val.sort(reverse=True)
print("Sorted list (descending):", val)   
