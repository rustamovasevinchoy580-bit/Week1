account1 = 150
account2 = 80
transfer_amount = 35
total = account1 + account2
print(f"Before transfer:")
print(f"Account 1: {account1}")
print(f"Account 2: {account2}")
print(f"Total:{total}")

account1 = account1 - transfer_amount
account2 = account2 + transfer_amount

total = account1 + account2

print(f'After transfer:')
print(f" Account 1: {account1}")
print(f"Account 2: {account2}")
print(f"Total: {total}")