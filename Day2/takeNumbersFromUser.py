def takeNumbersFromUser(arr):
    while True:
        num = input("enter a number or write done to exit:")

        if num.lower() == "done":
            break

        if not num.isnumeric():
            print("enter a valid num")
            continue

        num = int(num)
        arr.append(num)

    total = sum(arr)
    count = len(arr)
    if(count !=0):
        average = total / count 
    else:
        average = 0

    print("Total =", total)
    print("Count =", count)
    print("Average =", average)


arr = []
takeNumbersFromUser(arr)  
            
    
    
