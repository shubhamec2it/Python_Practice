<<<<<<< HEAD
#Strings are immutable
nm="!!!Puchu!! !!!!! !!!!!"

print(len(nm))#This will give the count of characters

print(nm.lower())#This will change the strings into lower case

print(nm.upper())#This will change the strings into upper case

print(nm.rstrip("!"))#This will strip only the trailing charactera,
#but it will not strips the leading characters

print(nm.replace("Puchu","Coco"))#With this you can replace any string characters

print(nm.split(" "))#split the strings at the whitespace " ". Or also we can say this will list the characters

blogHeading="introduction tO jS"

print(blogHeading.capitalize())#This capitalized method will turn only the first characters of strings to uppercase and the rest other characters of strings are turn to lowercase
#The strings has no effect if the first character is already uppercase

str1="Welcome to the Console !!!"

print(len(str1))

print(nm.center(50))#The center() method aligns the string to the center as per the parameter given by the user

a="!!Coco!!! !!!Coco!!!"
print(a.count("Coco"))#The count() methods return the no of times the given value has occured within the given string.

str2="Abracadabraapanty"

print(str2)
countstr2=str2.count("a")
print(countstr2)#The count() methods return the no of times the given value has occured within the given string.

print(str1.endswith("!!!"))#The endswith()method checks if the string endswith a given value. If yes then return True else return False.


#We can even also check for a value in-between the string by providing start and end index positions. 
print(str1.endswith("to", 4, 10))#The endswith()method checks if the string endswith a given value. If yes then return True else return False.

str1="He's name is Dan. He is honest man."

print(str1.find("is"))#The find() method searches for the first occurrence of the given value and returns the index where it is present. If given value is absent from the string then return -1.

#print(str1.index("ishh"))#The index()method searches for the first occurrence of the given value and return the index where it is present. If given value is absent from the string then raise an exception.

str1="WelcomToTheConsole"
print(str1.isalnum())#The isalnum()method returns True only if the entire strings only consists of A-Z, a-z, 0-9. If any other characters or punctuations are present ,then return False.

str1="Welcome"
print(str1.isalpha())#The isalnum()method returns True only if the entire strings only consists of A-Z, a-z. If any other characters or punctuations are present ,then return False.

str1="hello world"
print(str1.islower())#The islower()method returns True if all the characters in the string are lower case,else it returns False."

str1="We wish you a very Happy New Year\n"
print(str1.isprintable())#The isprintable()method returns True if all the values within the given string are printable, if not,then return False.


str1="     "#using Spacebar
print(str1.isspace())#The isspace()method returns True only and only if the strings contains white spaces, else returns False.
str1="      "#using Tab
print(str1.isspace())

str2="World Health Oraganization"
print(str2.istitle())#The istitle()method returns True only if the first letter of each word of the string is capitalized,else it returns False.
str3="To kill a Mocking bird"
print(str3.istitle())

str1="WORLD HEALTH ORGANIZATION"
print(str1.isupper())#The isupper()method returns True if allthe characters n the strings are upper case, else it returns False.


str4="Python is a Interpreted Language"
print(str4.startswith("Python"))#The startswith()method checks if the strings starts with a given value.If yes then return True, else return False.


str4="Python is a Interpreted Language"
print(str4.swapcase())#The swapcase()method changes the character casing of the strings.Upper case are converted to lower case and lower case to upper case .


str1="His name is Dan. He is honest man."
print(str1.title())#The title()method capitalizes each letter of the word within the string.

=======
#Strings are immutable
nm="!!!Puchu!! !!!!! !!!!!"

print(len(nm))#This will give the count of characters

print(nm.lower())#This will change the strings into lower case

print(nm.upper())#This will change the strings into upper case

print(nm.rstrip("!"))#This will strip only the trailing charactera,
#but it will not strips the leading characters

print(nm.replace("Puchu","Coco"))#With this you can replace any string characters

print(nm.split(" "))#split the strings at the whitespace " ". Or also we can say this will list the characters

blogHeading="introduction tO jS"

print(blogHeading.capitalize())#This capitalized method will turn only the first characters of strings to uppercase and the rest other characters of strings are turn to lowercase
#The strings has no effect if the first character is already uppercase

str1="Welcome to the Console !!!"

print(len(str1))

print(nm.center(50))#The center() method aligns the string to the center as per the parameter given by the user

a="!!Coco!!! !!!Coco!!!"
print(a.count("Coco"))#The count() methods return the no of times the given value has occured within the given string.

str2="Abracadabraapanty"

print(str2)
countstr2=str2.count("a")
print(countstr2)#The count() methods return the no of times the given value has occured within the given string.

print(str1.endswith("!!!"))#The endswith()method checks if the string endswith a given value. If yes then return True else return False.


#We can even also check for a value in-between the string by providing start and end index positions. 
print(str1.endswith("to", 4, 10))#The endswith()method checks if the string endswith a given value. If yes then return True else return False.

str1="He's name is Dan. He is honest man."

print(str1.find("is"))#The find() method searches for the first occurrence of the given value and returns the index where it is present. If given value is absent from the string then return -1.

#print(str1.index("ishh"))#The index()method searches for the first occurrence of the given value and return the index where it is present. If given value is absent from the string then raise an exception.

str1="WelcomToTheConsole"
print(str1.isalnum())#The isalnum()method returns True only if the entire strings only consists of A-Z, a-z, 0-9. If any other characters or punctuations are present ,then return False.

str1="Welcome"
print(str1.isalpha())#The isalnum()method returns True only if the entire strings only consists of A-Z, a-z. If any other characters or punctuations are present ,then return False.

str1="hello world"
print(str1.islower())#The islower()method returns True if all the characters in the string are lower case,else it returns False."

str1="We wish you a very Happy New Year\n"
print(str1.isprintable())#The isprintable()method returns True if all the values within the given string are printable, if not,then return False.


str1="     "#using Spacebar
print(str1.isspace())#The isspace()method returns True only and only if the strings contains white spaces, else returns False.
str1="      "#using Tab
print(str1.isspace())

str2="World Health Oraganization"
print(str2.istitle())#The istitle()method returns True only if the first letter of each word of the string is capitalized,else it returns False.
str3="To kill a Mocking bird"
print(str3.istitle())

str1="WORLD HEALTH ORGANIZATION"
print(str1.isupper())#The isupper()method returns True if allthe characters n the strings are upper case, else it returns False.


str4="Python is a Interpreted Language"
print(str4.startswith("Python"))#The startswith()method checks if the strings starts with a given value.If yes then return True, else return False.


str4="Python is a Interpreted Language"
print(str4.swapcase())#The swapcase()method changes the character casing of the strings.Upper case are converted to lower case and lower case to upper case .


str1="His name is Dan. He is honest man."
print(str1.title())#The title()method capitalizes each letter of the word within the string.

>>>>>>> e7e341baaa0251327e559e979068178bcc7a4d2d
