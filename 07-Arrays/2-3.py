# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
week=[0,0,0,0]
food=0
transport=0
utilities=0
expences=0
for row in monthly_expenses:
    for item in row:
        expences+=item

for row in monthly_expenses:
    food+=row[0]
    transport+=row[1]
    utilities+=row[2]

i=0
for row in monthly_expenses:
    for item in row:
        week[i]+=item
    i+=1





# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food', food)
print('Transport:',transport)
print('Utilities:',utilities)
print('Week 1:',week[0])
print('Week 2:',week[1])
print('Week 3:',week[2])
print('Week 4:',week[3])
print('---------------')
print('TOTAL:',expences)