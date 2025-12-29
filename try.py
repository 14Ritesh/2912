# a=int(input("Enter 1st value : "))
# b=int(input("Enter 2nd value : "))
# try:
#     print(a/b)
# except:
#     print('cannot divide by zero')








# try:
#     a=int(input("Enter 1st value : "))
#     b=int(input("Enter 2nd value : "))
#     print(a/b)
# except ZeroDivisionError as message:
#     print('cannot divide by zero: ', message)
# except ValueError as message:
#     print("enter only integer: ", message)








# try:
#     a=int(input("Enter 1st value : "))
#     b=int(input("Enter 2nd value : "))
#     print(a/b)
# except (ValueError, ZeroDivisionError) as message:
#     print(message)











#IMP===DEFAULT EXCEPT BLOCK SHOULD BE IN LAST OTHERWISE IT THROWS SYNTAX ERROR=======================================
# try:
#     a=int(input("Enter 1st value : "))
#     b=int(input("Enter 2nd value : "))
#     print(a/b)
# except:
#     print('this is the deault part of except block')
# except (ValueError, ZeroDivisionError) as message:
#     print("enter only integer: ", message)









# try:
#     a=int(input("Enter 1st value : "))
#     b=int(input("Enter 2nd value : "))
#     print(a/b)
# except (ValueError, ZeroDivisionError) as message:
#     print("enter only integer: ", message)
# else:
#     print("everything is ok")









# try:
#     a=int(input("Enter 1st value : "))
#     b=int(input("Enter 2nd value : "))
#     print(a/b)
# except (ValueError, ZeroDivisionError) as message:
#     print("enter only integer: ", message)
# finally:
#     print("i will always executed")









# try:
#     a=int(input("Enter 1st value : "))
#     b=int(input("Enter 2nd value : "))
#     try:
#         print(a/b)
#     except ZeroDivisionError as message:
#         print(message)
# except ValueError as msg:
#     print(msg)









# try:
#     a=int(input("Enter 1st value : "))
#     b=int(input("Enter 2nd value : "))
#     print(a/b)
# except (ValueError, ZeroDivisionError) as message:
#     print("enter only integer: ", message)
# else:
#     print("there is no error in try block")
# finally:
#     print("i will always executed")








#USER DEFINED EXCEPTION  BY RAISE KEYWORD============================================
# bank_bal = 500
# if bank_bal<2000:
#     raise Exception("tour account balance is below accessing limit")
# else:
#     print("your amount has withdrawl")