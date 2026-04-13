listoflists= []
for i in range(1,4):
    rowlist=[]
    for j in range(1,i+1):
        rowlist.append(i*j)
    
    listoflists.append(rowlist)
    
print(listoflists)