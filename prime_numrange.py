left = int(input("Enter start "))
right = int(input("Enter end "))

for num in range(left, right + 1):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == 2:
        print(num)