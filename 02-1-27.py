numbers = [10, 20, 30, 40, 50]

numbers=numbers[1:4]
# del numbers[1]
print(numbers)

a = [10, 20, 30]
b = a

del a[0]

print(a)
print(b)

rohit = 'rohit',20,'python', 'DSA'

name, age, subject, purpose = rohit
print(purpose)

numbers = (10, 20, 30, 40, 50, 60)
nums1, *group, nums2 = numbers
print(group)