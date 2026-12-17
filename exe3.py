string="15"
number=7

#print(string+number) #this will give an error because we cannot add string and integer

#print((string)+number) #this will give the addition of string and integer after converting string into integer

string_number=int(string) #this will convert string into integer

sum=number+string_number
print("The sum of both the numberis: ", sum) #this will print the sum of both the numbers


#This is a test change
