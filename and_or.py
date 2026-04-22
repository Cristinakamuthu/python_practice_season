age=2
has_id = True
# both conditions need to be true
if age >= 18 and has_id:
    print("you can enter.")
else:
    print("you are too young")

# or one condition needs to be true

temperature = 35
is_summer = False

if temperature >30 or is_summer:
    print("it's hot!")

# not reverses the condition
is_raining = False

if not is_raining:
    print("Go outside")

# combination

age = 22
has_ticket = True
is_banned = False

if(age>=18 and has_ticket) and  not is_banned:
    print("Welcome!")

food_ready = True
hungry = True
eaten = True

ready_to_eat = food_ready and hungry and not eaten

def sign(x):
    pass




