score = 20
earned_point = 8
penalty = 3
starting_score = score

score = score + earned_point
print(f"After earning points {score}")

score = score - penalty
print(f"After penalty: {score}")

print(f"Starting score: {starting_score}")
print(f"Final score: {score}")