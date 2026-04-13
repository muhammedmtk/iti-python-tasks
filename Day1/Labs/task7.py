n =input("Enter a number")
while not n.isdigit():
    n= input("Enter a valid number")
    
n = int(n)
for i in range(n):
    spaces = " " * (n-i)
    stars = "*" * (i+1) 
    print(spaces+stars)
    
    
    