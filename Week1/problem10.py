x = 3
y = 2
start_x = x
start_y = y

x = x + 8
y = y+ 5
print(f"({x} , {y})")
x = x- 4
y = y - 9
print(f"({x}, {y})")

dx = start_x - x
print(f"dx: {dx}")
dy = start_y - y
print(f"dy: {dy}")

x = x + dx
y = y + dy
print(f"({x}, {y})")
