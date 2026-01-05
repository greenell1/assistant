

import groq


def school_age_calculator(age,name):
    if age < 3:
        print("Enjoy the time", name,"is only", age)
    elif age == 5:
        print("Have fun in kindergarden", name)
    else: 
        print(name, "Is a big boy")

school_age_calculator(5,"Thomas")
