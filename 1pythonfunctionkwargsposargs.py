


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

