
"""

positional args order matters 
kwargs no matter because it converts into dictionary which is ordered in python 3.7 and above
"""

dictionary = {
    "zebra" : 2,
    "giraffe" : 3,
    "anaconda" : 4,
}


print(dictionary)



#  **  this is going to convert the parameter into dict


def funct(**name):
    print(name)


funct(name = "zebra")




def funct(name , /):   #restricts kwargs to be passed as positional arguments no kwargs allowed !
    print(name)


# funct(name = "zebra")
funct("zebra")


###kwargs only 

def funct(posParams, *, name):  
    print(name , " is a", posParams)


# funct(name = "zebra")
funct("posParam", name = "zebra")





##mix of kwargs and positional arguments
###  / se phle tk positional arguments allowed and after / only kwargs allowed 

def function( name, /, *, object):
    print("hello", name, "this is a", object["animal"])

object = {
    "animal": "giraffe",
}

function("zebra", object = object)



def my_function(*kids):
  print(type(kids))
  print("The youngest child is " + kids[2])

my_function("Emil", "Tobias", "Linus") 



def my_function(**kid):   #kwargs ---->dictionary
  print("His last name is " + kid["lname"])

obj = {
  "lname": "Jain",
}

my_function(**obj)  #dictionary ---> kwargs 

my_function(fname = "Rishi", lname = "Jain")

print(obj)  # this will unpack the dictionary into keyword arguments