# 1.
lis = [5,6,7,1,0,3]
target = 8

for i in range(len(lis)):
    for j in range(len(lis)):
        if lis[i] + lis[j]== target:
            print(lis[i],lis[j]+lis[4])


        


# 2. 

li = ["Kite","Apple","King","Banana","cat"]
vowels = "aeiouAEIOU"

for word in li:
    count = sum(1 for c in word if c in vowels)
    if count>2:
        print(word) 


            
3.
lis = [1,2,[3,5,[6],7],10,[11]]
res = []
solution 1 
for i in lis:
    if isinstance(i,int):
        res.append(i)
    else:
        res.extend(i)

# print(res)
for j in res:
    if isinstance(j,int):
        out.append(j)
    else:
        out.extend(j)
print(out)

solution 2 hint for chatgpt
for i in lis:
    if isinstance(i,int):
        res.append(i)
    else:
        for j in i:
            if isinstance(j,int):
                res.append(j)
            else:
                for k in j:
                    res.append(k)
        
    
print(res)


# # 4. 
# left

# 6

# dic = [{"name":"Banana","price":45},{"name":"Chicku","price":55}]
# total = 0
# for i in dic:
#     total+=i["price"]
# print(total)


# 7. 

# lis = [5,8,9,1,0]

# for i in reversed(lis):
#     if i%2==0:
#         print(i)
   

