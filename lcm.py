largest_number = int(input("Enter the largest number: "))
smallest_number = int(input("Enter the smallest number: "))

if largest_number > smallest_number:
    greater = largest_number
else:
    greater = smallest_number

while True:
    if [greater % largest_number == 0] and [greater % smallest_number == 0]:
        lcm = greater * 2
        break
    greater += 1

print(f"The LCM is {lcm}")


