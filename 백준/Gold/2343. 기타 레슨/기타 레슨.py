import sys
input = sys.stdin.readline

N, M = map(int, input().split())
arr = list(map(int, input().split()))

br = 1
video_time = 0

left = max(arr)
right = sum(arr)
while left <= right:
    mid = (left + right) // 2

    br = 1
    video_time = 0
    for num in arr:
        if video_time + num > mid:
            br += 1
            video_time = num
        else:
            video_time += num

    if br > M:
        left = mid + 1
    else:
        right = mid - 1

print(left)