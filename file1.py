#FILE HANDLING=========================

# f = open(r"D:\python-wipro\29-12\myfile.txt", "w")
# print("name of file: ", f.name)
# print("filemode: ", f.mode)
# print("readable: ", f.readable)
# print("writable: ", f.writable)
# print("file closed: ", f.closed)
# f.close()
# print("file closed: ", f.closed)

#PERFORMING WRITE OPERATIONS==================
# f = open(r"D:\python-wipro\29-12\myfile.txt", "w")
# f.write("\n Nagpur is a smart city")
# f.close()
# print("file operation is done")


# f = open(r"D:\python-wipro\29-12\myfile.txt", "a")
# f.write("\n Pune is a smart city")
# f.close()
# print("file operation is done")



#INSERTING FILES=================================
# f = open(r"D:\python-wipro\29-12\myfile.txt", "w")
# mylist = ["ritesh"," ", "Naman"," ", "Aman"]
# f.writelines(mylist)
# f.close()
# print("Written has work done successfully")



# f = open(r"D:\python-wipro\29-12\myfile.txt", "w")
# mytuple = ("Ritesh"," ", "Naman"," ", "Aman")
# f.writelines(mytuple)
# f.close()
# print("Written has work done successfully")










#READING DATA FROM FILE==================================
# f = open(r"D:\python-wipro\29-12\myfile.txt", "r")
# print(f.read())
# f.close()




# with open(r"D:\python-wipro\29-12\myfile.txt", "w") as f:
#     f.write("amit\n")
#     f.write("ashish\n")
#     f.write("prashant\n")
#     print("file closed: ", f.closed)
# print("file closed: ", f.closed)




#OPERATIONS WITH CSV FILE===================================================
# import csv
# f = open(r"D:\python-wipro\29-12\student.csv", "a", newline="")
# a = csv.writer(f)
# # a.writerow(["studentID", "rollno", "name", "mobileno"])
# studentID = int(input("enter the student ID: "))
# rollno = int(input("enter the rollno: "))
# name = input("enter the name: ")
# mobileno = int(input("enter the mobileno: "))
# a.writerow([studentID, rollno, name, mobileno])
# print("record is saved")













# import csv  
# f = open(r"D:\python-wipro\29-12\student1.csv","a",newline="")  
# a = csv.writer(f) # here it will return csvwriter object  
# # a.writerow(["rollno","name","mobileno","p1","p2","p3","total","percentage","email","result"])  # we are creating a column  
# rollno = int(input("Enter your roll number"))  
# name   = input("Enter your name")  
# mobileno= int(input("Enter your mobile no"))  
# email=input("enter your email")
# p1=int(input("Enter p1 marks : "))
# p2=int(input("Enter p2 marks : "))
# p3=int(input("Enter p3 marks : "))
# total = p1 + p2 + p3
# percentage = total / 3
 
# print("Total:", total)
# print("Percentage:", percentage)
 
# if p1 >= 40 and p2 >= 40 and p3 >= 40:
#     result = "Pass"
# else:
#     result = "Fail"
# a.writerow([rollno, name, mobileno, p1, p2, p3, total, percentage, email, result])
 
# f.close()





f = open(r"D:\python-wipro\29-12\student1.csv", "r")
print(f.read())
f.close()
