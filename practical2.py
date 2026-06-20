 #MANAS DESHMUKH 25ET016

basic_salary = float(input("enter basic salary:"))

ta=basic_salary*0.05

hra=basic_salary*0.01

gs=ta+hra+basic_salary
print("grosssalary is",gs)
professionaltax=0.2*gs
netsalary=gs-professionaltax
print("netsalary is",netsalary)
