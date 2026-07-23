#Python program to print a star pattern based on the number of rows specified by the user 
#Get the number of rows from the user 
n=int(input("Enter the number of rows: "))
for i in range(1, n+1):
     for j in range(i):
         #Print star, end with space instead of a new line
         print('*', end='')
         #After each row print a new line
         print()