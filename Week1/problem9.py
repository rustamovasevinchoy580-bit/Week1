lap1_min = 2
lap1_sec = 15
lap2_min = 2
lap2_sec = 8
lap3_min = 2
lap3_sec = 22

lap1_total_time = lap1_min * 60 + lap1_sec
lap2_total_time = lap2_min * 60 + lap2_sec
lap3_total_time = lap3_min * 60 + lap3_sec

total_time = lap1_total_time + lap2_total_time + lap3_total_time
average_time = total_time // 3

target_min = 6
target_sec = 30
target_total = target_min * 60 + target_sec
needed_lap3 = target_total - (lap1_total_time + lap2_total_time)
shorter_by = lap3_total_time - needed_lap3


print(f"Lap1_time: {lap1_total_time}")
print(f"Lap2_time: {lap2_total_time}")
print(f"Lap3_time: {lap3_total_time}")
print(f"Total_time: {total_time}")
print(f"Average_time: {average_time}")
print(f"Needed_lap3: {needed_lap3}")
print(f"Shorter_by: {shorter_by}")