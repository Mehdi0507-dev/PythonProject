import random
def roll():
    d1 = random.randint(1,6)
    d2 = random.randint(1,6)
    print(f'dice: {d1} + {d2} = {d1 + d2}')
    return d1 + d2
total = roll()
if total in(7,11):
    print("You win")
elif total in(2,3,12):
    print("You lose")
else:
    point = total
    print(f'point is:  {point}')
    while True:
        total = roll()
        if total == point:
            print("You win")
            break
        elif total == 7:
            print("You lose")
            break