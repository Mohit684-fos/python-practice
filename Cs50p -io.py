
 #i/0 formate codes
with open ("name.txt") as f:
	lines = f.readlines()
#	for line in file:
	#	print("hello", line) 
# so we can also write this as 
for line in lines :
	print("hello", line.rstrip())

print(	)
# to make it even more short
with open ("name.txt") as f:
	for line in f:
		print("hello ,", line.rstrip())
		
		
print(	)

# to sort the file 
names=[]
with open ("name.txt") as f:
	for line in f:
		names.append(line.rstrip())
		
for name in sorted(names):
	print(f"hello,{name}") # to make the sort in reverse order us sorted (name , reverse=ture )
 
print(	)
# new formate task

students=[]

with open("students.csv") as f:
	for line in f:
		name , house= line.rstrip().split(",")
		student = {"name":name , "house": house}
		students.append(student)
		
for student in students:
	print(f"{student['name']} is in {student['house']}")
	
	
# there are many formate to write the same code 
print(	)

students=[]

with open("students.csv") as f:
	for line in f:
		name , house= line.rstrip().split(",")
		student = {"name":name , "house": house}
		students.append(student)
		
		def get_name(student):
			return student["name"]
			
for student in sorted(students,key=get_name):
	print(f"{student['name']} is in {student['house']}")
	

# the other one
print(	)

students=[]

with open("students.csv") as f:
	for line in f:
		name , house= line.rstrip().split(",")
		student = {"name":name , "house": house}
		students.append(student)
			
for student in sorted(students,key=lambda student: student ["name"]):
	print(f"{student['name']} is in {student['house']}")
	
	
	
# now we use liberies to do our task in better way 
# so we are going to do both reading and writing task here 
#	

# For the reading
print(	)

import csv 

students=[]
with open("students1.csv") as f:
	reader= csv.DictReader(f)
	for row in reader:
		students.append({"name": row["name"], "home": row["home"]})
	
for student in sorted(students,key=lambda student: student["name"]):
	print(f"{student["name"]} is from {student["home"]}")
	
# for writing 
print(	)


import csv 

name= input("enter your name? ")
home= input("enter your home? ")

with open("students1.csv","a") as f:
	writer= csv.DictWriter(f,fieldnames= ["name","home"])
	writer.writerow({"name": name,"home": home})	
	




