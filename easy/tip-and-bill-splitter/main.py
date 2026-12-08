print('Greetings, lets split this bill accordingly!')
total_people = int(input('How many people are we splitting the bill with? '))
total_bill = float(input('What is the total? '))
tip_percentage = float(input('What is the percentage of the tip? '))

print(f'tip_percentage = {tip_percentage}')

total_bill_with_tip = float(total_bill * ((tip_percentage / 100) + 1))

print(f'total_bill_with_tip = {total_bill_with_tip}')

per_person_charge = int(total_bill_with_tip) // total_people

print('----------------------------')
print(f'There are {total_people}, so each person will be paying {per_person_charge}')
print(f'The total with the tip is {total_bill_with_tip}')