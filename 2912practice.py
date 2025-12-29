# def differenceofsum(n,m):
#     d = 0
#     n_d = 0
#     for i in range(1, n+1):
#         if i%m == 0:
#             d += i
#         else:
#             n_d += i
#     return n_d - d
# print(differenceofsum(30,6))







#==============================CALCULATE DISTANCE BETN TWO POINTS==========================================
# import math
# def calculatedist(x1, x2, y1, y2):
#     return math.sqrt((x2-x1)**2 + (y2-y1)**2)
# x1, y1 = 1,1
# x2, y2 = 2,8
# x3, y3 = 3,6

# d1 = calculatedist(x1,y1,x2,y2)
# d2 = calculatedist(x2,y2,x3,y3)
# d3 = calculatedist(x1,y1,x3,y3)

# print(d1)
# print(d2)
# print(d3)







#=================================REPLACE LETTEERS BY ITS COUNT=========================================
# name = 'aabbbbeeeeeffggg'
# newname = {}
# for i in range(len(name)):
#     key = name[i]
#     count = 0
#     for j in range(len(name)):
#         if key == name[j]:
#             count+=1
#             newname[key] = count
#     print(newname)








#=================================================================shift all stars to leftmost==============
name = 'prashant*is*a*good*programmer'
star_count = name.count('*')
newname = name.replace('*','')
result = "*" * star_count + newname
print(result)
