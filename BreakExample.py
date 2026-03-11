for num in range(1, 10):
    if num == 5:
        print("Reached 5, breaking the loop...")
        break
    print(num)


for num in range(1, 10):
    if num == 5:
        print("Skipping 5...")
        continue
    print(num)

