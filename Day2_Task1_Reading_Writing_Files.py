
print("*******Text File********")
with open("Student.txt", "w") as file:
    file.write("Arun \n")
    file.write("Priya \n")
    file.write("Rahul \n")
    file.write("Dhivya \n")
    file.write("Karthik \n")

print("Executed")


with open("Student.txt", "r") as file:
    index = 1
    for i in file:
        print(index,".", i)
        index +=1  

print("*******CSV********")
import csv


with open('students_data.csv', mode='w',newline='') as file:
    writer = csv.writer(file)   
    writer.writerow(['Name', 'Mark'])
    writer.writerow(['Rob', '40'])
    writer.writerow(['Ram', '50'])
    writer.writerow(['Ren', '60'])
    writer.writerow(['Alen', '78'])
    writer.writerow(['Priya', '99'])


with open('students_data.csv', mode='r',newline='') as file:
    reader = csv.DictReader(file)
    Data=[]
    for i in reader:
        Data.append(i)

    for i in Data:
        print(i)

print("*******JSON********")
import json

datas = {
    "Name": "Ram",
    "age":23,
    "City":"Chennai",
     "Eligible": True
    
}

with open("students.json","w") as file:
    json.dump(datas,file,indent=2)


with open("students.json","r") as file:
    load=json.load(file)

print(load["Name"])
print(load["age"])
print(load["City"])
print(load["Eligible"])

    
print("*******Missing File Handling with Exception********")
try:
    with open("missing.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("Missing.text-> ","Error: File not found!")



# when you would use conda instead of venv
#1. when your project requires non-Python dependencies, such as C/C++ libraries, CUDA toolkits, or specific system binaries like GDAL and FFmpeg.
#2.It is also ideal for data science and machine learning workflows where managing complex, compiled packages like NumPy, PyTorch, or SciPy is much faster using Conda's pre-built binaries.
#3.Finally, choose Conda if you need to manage multiple programming languages (like R or Julia) or install different versions of the Python interpreter itself within a single environment.
