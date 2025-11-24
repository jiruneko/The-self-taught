def print_it(n):
    for i in range(n):
        print(i)
    for i in range(n):
        print(i)
        for j in range(n):
            print(j)
            for h in range(n):
                print(n)

customers = ["Lexi", "Britney", "Danny", "Bobbi", "Chris"]
for customer in customers:
    if customers[0] == 'B':
        print(customer)

numbers = [1, 2, 3, 4, 5]
# for i in numbers:
#     for j in numbers:
#         x = i * j
#         print(x)

for i in numbers:
    for j in numbers:
        for h in numbers:
            x = i + j + h
            print(x)