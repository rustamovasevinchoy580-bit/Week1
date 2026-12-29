budget = 200
notebook_count = 12
notebook_price = 6
pen_count = 8
pen_price = 3
room_hire = 50

notebook_total = notebook_count * notebook_price
pen_total = pen_count * pen_price
total_spending = notebook_total + pen_total + room_hire

remaining_budget = budget - total_spending

print(f"Budget: {budget}")
print(f"Notebook total: {notebook_total}")
print(f"Pen total: {pen_total}")
print(f"Room_hire: {room_hire}")
print(f"Total spending: {total_spending}")
print(f"Remaining budget: {remaining_budget}")