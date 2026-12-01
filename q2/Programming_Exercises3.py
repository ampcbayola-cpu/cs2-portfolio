#1 : Science Club Supply Organizer
supply = ["Glue","Scissors","Paper"]

print("Science Club Supply Organizer\n", "Original Supplies:\n", supply)

supply.append("Tape")
print("After adding Tape:\n", supply)

supply.insert(1,"Markers")
print("After inserting Markers:\n", supply)

supply.remove("Glue")
print("After removing Glue:\n", supply)

#2 : Classroom Attendance Counter
attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]

print("Classroom Attendance Counter")

count = 0
for record in attendance:
  StudentNum = count+1
  print("Student", StudentNum, record)
  count = StudentNum

print()

print("Attendance Summary:")
print("Total Students: ", len(attendance))
present = attendance.count("Present")
absent = attendance.count("Absent")
print("Present:", present)
print("Absent: ", absent)
