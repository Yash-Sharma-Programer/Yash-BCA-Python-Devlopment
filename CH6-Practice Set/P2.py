m1 = int(input("Enter marks in subject 1 out of 100\n"))
p1 = (m1/100) * 100 
m2 = int(input("Enter marks in subject 2 out of 100\n"))
p2 = (m2 / 100) * 100
m3 = int(input("Enter marks in subject 3 out of 100\n"))
p3 = (m3 / 100) * 100
Total_Marks = 300 
Marks_obtained = m1 + m2 + m3 
per = (Marks_obtained / Total_Marks) * 100
if( per >= 40):
    print("Passed")

else: 
    print("Failed")