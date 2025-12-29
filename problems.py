# matrix = [

#     [100, 198, 333, 323],

#     [122, 232, 221, 111],

#     [223, 565, 245, 764]

# ]
 
# for row in matrix:

#     print(max(row))













# num = int(input("Enter the number to secure: "))
 
# digits = list(str(num))
# count = 0
# checked = []
 
# for i in digits:
#     if i not in checked:
#         if digits.count(i) > 1:
#             count += 1
#         checked.append(i)
 
# if count == 0:
#     print("The key is:", -1)
# else:
#     print("The secret key is:", count)






#==========sum of ADJACENT distances================================
# nums = [10, 15, 12, 20]
# total = 0

# for i in range(len(nums) - 1):
#     diff = abs(nums[i+1] - nums[i])
#     total += diff

# print("Sum of adjacent differences =", total)









x,y,z   = map(int, input().split()) #x=6
mylist =[]  # 29 38 12 48 39 55
for i in range(x):
    a = int(input())
    mylist.append(a)
 
for j in mylist:# j=2:12
    if j>= y and j<=z:
        print(j, end=' ')