import os

os.system("cls" if os.name == "nt" else "clear")
name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)

hours = []
for line in handle:
    if line.startswith("From "):
        time = line.split(" ")[6]
        hour = time.split(":")[0]
        hours.append(hour)

counts = []
hours_set = set(hours)
for hour in hours_set:
    count = len([hour for time in hours if hour == time])
    counts.append(count)

hours_counts = zip(hours_set, counts)

hrs_cts_sorted = sorted(hours_counts)

for hour, count in hrs_cts_sorted:
    print(hour, count)
