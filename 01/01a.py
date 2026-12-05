with open('input') as f:
    full = f.read()

counter = {}
all_numbers = full.split('\n')
for number in all_numbers:
    if int(number) in counter.keys():
        counter[int(number)] += 1
    else:
        counter[int(number)] = 1

sorted_numbers = sorted(counter.items(), key=lambda n: n[1])
top_3_multiplied = sorted_numbers[-3][0] * sorted_numbers[-2][0] * sorted_numbers[-1][0]
print(top_3_multiplied)
