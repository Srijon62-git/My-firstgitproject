print ("--------Student Marks Calculation---------")
name=input("Enter Student Name:")
sub1=float(input("Enter Marks in English:"))
sub2=float(input("Enter Marks in Computer Science:"))
sub3=float(input("Enter Marks in Mathematics:"))
sub4=float(input("Enter Marks in Physics:"))
sub5=float(input("Enter Marks in Chemistry:"))
total= sub1+sub2+sub3+sub4+sub5
percentage=total/5
print("\n----Result----")
print("Students Name:",name)
print("Total Marks:",total,"/500")
print("Percentage:",percentage,"%")
if percentage>=90:
    print("Garde:A+")
elif percentage>=80:
    print("Grade:A")
elif percentage>=70:
    print("Grade:B")
elif percentage>60:
    print("Grade:C")
elif percentage>=40:
    print("Grade:D")
else:
    print("Grade:F")

print("Thank You")
