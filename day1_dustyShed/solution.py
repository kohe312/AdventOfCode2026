from collections import Counter

with open("input.txt", "r", encoding="utf-8") as file:
    #.strip() removes trailing newline (\n) characters and extra whitespace
    row_counts = Counter(line.strip() for line in file if line.strip())

most_product = 1
#get the 3 most often occuring values row
for row, count in row_counts.most_common(3):
    most_product = int(row) * most_product

print("product of 3 most often: " + str(most_product))

#get the 3 least often recurring values
least_common = row_counts.most_common()[:-4:-1]
least_product = 1

for row, count in least_common:
    least_product = int(row) * least_product

print("product of 3 most often: " + str(least_product))
