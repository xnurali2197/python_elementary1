# 1
n = int(input("Enter N: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()

# 2
n = int(input("Enter N: "))
for i in range(2, n + 1):
    prime = True
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            prime = False
            break
    if prime:
        print(i, end=" ")
print()

# 3
nums = list(map(int, input("Enter numbers: ").split()))
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] > nums[j]:
            nums[i], nums[j] = nums[j], nums[i]
print(nums)

# 4
nums = list(map(int, input("Enter numbers: ").split()))
max_count = 0
most = None
for x in nums:
    c = nums.count(x)
    if c > max_count:
        max_count = c
        most = x
print(most)

# 5
sentence = input("Enter sentence: ")
print(len(sentence.split()))
