from menu import MENU, resources, profit

def checkin(items):
    for i in items:
        if items[i] <= resources[i]:
            return True
        print('not enough item')
        return False
    

def take_money():
    total = int(input("enter money"))
    return total

def calc(taken, used):
    if taken >= used:
        print(f'here is your change{used-taken}')
        global profit
        profit += used
        return True
    print(f'insufficent money. you need {used}')
    return False
        

def coffee_adj(x):
    for i in x['ingredients']:
        resources[i] -= x['ingredients'][i]
        print('remaining resorce', resources)

on = True

while on:
  
    print("\n"*5, MENU, resources, profit)
    user_in = input("What you want?? e,l,c").lower()
    
    drink = MENU[user_in]
    if checkin(drink['ingredients']):
        if calc(take_money(), drink['cost']):
            coffee_adj(drink)