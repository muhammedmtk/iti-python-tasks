def oddEven(arg: int):
    if arg % 3 == 0 and arg % 5 == 0:
        return "FizzBuzz"
    elif arg % 3 == 0:
        return "Fizz"
    elif arg % 5 == 0:
        return "Buzz"
    else:
        return "not divide by any"
        
print(oddEven(3))   
print(oddEven(5))   
print(oddEven(15))  
print(oddEven(7))