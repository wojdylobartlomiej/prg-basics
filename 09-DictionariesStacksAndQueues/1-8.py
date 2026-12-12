price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}
calosc=0
popr=0
for key, value in price_list.items():
    print(f"{key}: {value}")
    calosc+=value
round(calosc,2)
print(calosc)

for key, value in price_list.items():
    value=value-(0.1*value)
    value=round(value,2)
    print(f"{key}: {value}")
    popr+=value
print(popr)