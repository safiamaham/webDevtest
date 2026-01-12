name=input("Enter Your Name:")
roll=int(input("Enter Your Roll Number:"))
eng=int(input("Enter Your English Marks Out Of 100:"))
maths=int(input("Enter Your Maths Marks Out Of 100:"))
physics=int(input("Enter Your Physics Marks Out Of 100:"))
chem=int(input("Enter Your Chemistry Marks Out Of 100:"))
islamiat=int(input("Enter Your English Marks Out Of 100:"))
total=500
obtainmarks=eng+maths+physics+chem+islamiat
per=(obtainmarks/total)*100
if per>=90:
    print(f"Dear {name}: Congratulation , You Have Got A++ Grade.")
elif per>=80:
    print(f"Dear {name}: Congratulation , You Have Got A+ Grade.")
elif per>=70:
    print(f"Dear {name}: Congratulation , You Have Got A Grade.")
elif per>=60:
    print(f"Dear {name}: Congratulation , You Have Got B Grade.")
elif per>=50:
    print(f"Dear {name}: Congratulation , You Have Got C Grade.")
elif per>=40:
    print(f"Dear {name}: Congratulation , You Have Got D Grade.")
else:
    print(f"Dear {name} , You Have Failed .")