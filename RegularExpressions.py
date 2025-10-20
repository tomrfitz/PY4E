import re

# with open("regex_sum_1701709.txt", "r") as f:
#     data = f.read()
# f.close()

# nums = re.findall(r"[0-9]+", data)

# sums = sum([int(num) for num in nums])

# print(sums)

print(
    sum(
        [
            int(num)
            for num in re.findall(r"[0-9]+", open("regex_sum_1701709.txt", "r").read())
        ]
    )
)
