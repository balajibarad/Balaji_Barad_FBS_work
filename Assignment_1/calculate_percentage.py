#write a program to calculate the precentage of student based on marks of any 5 subjects

#take input for subject,

sub1 = float(input('Enter the subject 1 marks: '))
sub2 = float(input('Enter the subject 2 marks: '))
sub3 = float(input('Enter the subject 3 marks: '))
sub4 = float(input('Enter the subject 4 marks: '))
sub5 = float(input('Enter the subject 5 marks: '))

#making total of all 5 subject
total=sub1+sub2+sub3+sub4+sub5
percentage = (total/500)*100 
print("Total Marks =", total)
print("Percentage =", percentage, "%")