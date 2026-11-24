N = int(input())
N_list = list(map(int, input().split()))

M = int(input())
M_list = list(map(int, input().split()))

counter = {}

for num in N_list:
    if num in counter:
        counter[num] += 1
    else:
        counter[num] = 1

for num in M_list:
    print(counter.get(num, 0), end=' ')
