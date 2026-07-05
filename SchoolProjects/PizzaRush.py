import random
import time

'''
1. Open Text File
2. Grab user guess for each order item
3. Create a list of user guesses
4. Create a separate list for toppings
5. Compare user guesses with correct orders and tell user if its correct
'''

# Find TXT file, divide customer orders into 'blocks'
with open("orders.txt", 'r') as file:
    contents = file.read()
    blocks = contents.split('customer: ')
    blocks = [b.strip() for b in blocks if b.strip()]

def user_guess(item):
    if item == 'customer':
        guess = input('What was the customers name?: ')
    elif item == 'size':
        guess = input('What was the pizza size?: ')
    elif item == 'crust':
        guess = input('What was the pizza crust?: ')
    elif item == 'toppings':
        guess = input('What was the pizza toppings?: ')
    elif item == 'drink':
        guess = input('What was the pizza drink?: ')
    return guess

def answer_list():
    answers = []
    answers.append(user_guess('customer'))
    answers.append(user_guess('size'))
    answers.append(user_guess('crust'))
    answers.append(user_guess('toppings'))
    answers.append(user_guess('drink'))
    return answers

def answer_check(correct_answers):
    answers = answer_list()
    order_type = ['customer', 'size', 'crust', 'toppings', 'drink']
    score = 0
    for n in range(len(answers)):
        if answers[n].strip().lower() == correct_answers[n].strip().lower():
            print(f'Correct! {order_type[n]} was {correct_answers[n]}')
            score += 1
        else:
            print(f'You guessed {answers[n]}, but {order_type[n]} was {correct_answers[n]}')
    print(f'You guessed {score} correct')

def main():
    order = random.choice(blocks)  # Selects random order
    items = order.split('\n')  # Divides order into list
    customer = items[0].strip()  # Customer (spaces removed)
    # -- .split(':')[1].strip() -- this splits item from category and removes spaces
    size = items[1].split(':')[1].strip()
    crust = items[2].split(':')[1].strip()
    toppings = items[3].split(':')[1].strip()
    drink = items[4].split(':')[1].strip()
    correct_answers = [customer, size, crust, toppings, drink]
    print(order)
    time.sleep(6)
    print('\n' * 100)
    answer_check(correct_answers)

main()