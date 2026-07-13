                                       # Password Generator Made By :- SHARAD SHARMA
                            #TASK-3: PASSWORD GENERATOR USING PYTHON COMPLETED ON 20-06-2026
                                        # BY CodSoft Technologies Pvt. Ltd.       

# Here we use the random annd string module.....


import string
import random

# here we define the main function to generate the password and take input from user for password length.....

if __name__ == "__main__":
 
    # here we define the lower case, upper case, digits and punctuation symbols in the form of string module......
    
    s1= string.ascii_lowercase
    s2= string.ascii_uppercase
    s3= string.digits
    s4= string.punctuation
    
    # here we take variable for password length as "plen" and take input from user for password length.....
    
    plen = int(input("Enter password length:-\n"))
    
    # here we create a list "s" and extend the list with lower case, upper case, digits and punctuation symbols.....
    
    s = []
    s.extend(s1)
    s.extend(s2)
    s.extend(s3)
    s.extend(s4)
    
    # here we shuffle the list "s" to random wise by the order of characters.....
    
    random.shuffle(s)
    
    # here we use the join function to join the characters from the list "s" and slice the list
    # from 0 to plen to get the required password length........
   
    password = "".join(s[0:plen])
    print("Your password is:-\n", password)
                 
                 
                 
                 
                