#naming function
#make sure to use small letters, use underscore for multiple names
def greet_user(first_name, last_name):
    print(f"helloooo {first_name} {last_name}")
    print("who the fuck are you talking to??")


print("start")
greet_user('kofi','kim')
greet_user(first_name='yaw',last_name='kim') #keyword argument
greet_user('yaw',last_name='kim') #positional argument comes before keyword arg.

print("end")

def start(numb):
   # print( (numb * numb))
   return (numb * numb) # every function has to return zero, so you have to set the return to something to remove it from 0
print(start(7))





