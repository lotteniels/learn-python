## modules are files with organized python code  that can be reused
def lbs_to_kg(weight):
    return weight * 0.45

def kg_to_lbs(weight):
    return weight / 0.45


# find max of a list of numbers
# the put it in a module ,then call the function


def find_max(listnum):
    maximum = listnum[0]
    for num in listnum:
        if num >  maximum:
             maximum = num
    return  maximum




