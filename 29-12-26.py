#################NESTED LOOP
##Multiplication table 
# for i in range(1,20):
#     for j in range (1,11):
#         print(f"{i} X {j}= {i*j}")

##Rectangle pattern
# for i in range(1,4):
#     for j in range(1,4):
#         print("*", end="")
#     print("")

## Right angled triagnle
# for i in range(1,6):
#     for j in range(1,11):
#         print("*",end="")
#     print("")

#all possible pair
# numbers = [1, 2, 3, 4]
# for i in range(0, len(numbers) + 1):
#     for j in range(0, len(numbers) + 1):
#         if i>j or i==j: 
#             continue
#         print(numbers[i:j])
# print(len(numbers))

#Find duplicate values by nested loop
# numbers = [10, 20, 30, 20, 40, 10]
# duplicate=[]
# for i in range(0, len(numbers)):
#     num1=numbers[i]
#     for j in range(0, len(numbers)):
#         if i==j:
#             continue
#         num2=numbers[j]
#         if num1 == num2 and num1 not in duplicate:
#             duplicate.append(num1)

# print(duplicate)
# for i in duplicate:
#     print(f"{i} is duplicate")

##### Two sum dsa challenge
# numbers = [2, 7, 11, 15]
# target = 9



# for i,a in enumerate(numbers):
#     for j,b in enumerate(numbers):
#         if i==j:
#             continue
#         if a+b == target:
#             print(f"sum of {a} and {b} is equal to target {target}")

#Right angled trianngle

# for i in range(0, 6):
#     for j in range(i+1):
#         print('*', end="")
#     print("")

##Leetcode problem
#don't use max
#dont' use any list comprehension
# accounts = [
#     [1, 2, 3],
#     [3, 2, 1],
#     [13, 2, 1],
#     [3, 12, -11]

# ]

# def maximumWealth(accounts):
#     # Your code here
#     max_wealth=0

#     for i in accounts:
#         each=0
#         for j in i:
#             each+=j
#         if max_wealth<each:
#             max_wealth=each     

#     return max_wealth   
    
            
# print(maximumWealth(accounts))

# numbers = [0,1,0,3,1,88,2,4,5,0,3,12]

# def moveZeroes(nums):
#     result=[]
#     count_zero=0
#     for num in nums:
#         if num==0:
#             count_zero+=1
#         else:
#             result.append(num)
#     for i in range(count_zero):
#         result.append(0)
#     return result

# print(moveZeroes(numbers))

# number = [-1,0,0,0,0,3,3]

# def removeDuplicates(nums):
#     unitque = dict.fromkeys(nums)
#     nums[:]=list(unitque) 

# removeDuplicates(number)
# print(number)

# def isAnagram(s, t):
#     frequency_t={}
#     frequency_s={}
#     for i in s:
#         if i in frequency_s:
#             frequency_s[i]+=1
#         else:
#             frequency_s[i]=1
#     for j in t:
#         if j in frequency_t:
#             frequency_t[j]+=1
#         else:
#             frequency_t[j]=1
#     print(frequency_s, frequency_t)
#     return frequency_s==frequency_t

# print(isAnagram('anagram','nagaram'))

# print([1,2,3]==[3,2,1])
# print([1,2,3]==[1,2,3])
# print({1,2,3}=={3,2,1})

# ## List comprehension
# number=[1,2,6,7,8,-10,82]
# number2=[1,2,3,6,4,23,2]

# squared_number=[x*x for x in number]
# print(squared_number)

# even_only = [x for x in number if x%2==0]
# print(even_only)

# odd_only = [x for x in number if x%3==0]
# print(odd_only)

# # number.append([10,20,30])
# number.extend([33,22])

# print(number)

# absolute = [abs(x) for x in number]
# print(absolute)

# pairs = [(x,y) for x in [1,2] for y in [3,4]]
# print(pairs)
# number=[1,2,3]
# new_num = [0,*number,4,5]
# print(new_num)

# name = [*'cat']
# print(name)

# data={'name':'rohit', 'age':22}
# print(data.get('age'))

# nums = [10, 20, 30, 20, 40, 50]
# print(nums)
# nums.insert(2,11)
# print(nums)
# nums.extend([60,70])
# print(nums)
# nums.pop(4)
# print(nums)

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# squared_matrix = [[number**2 for number in row] for row in matrix]
# print(squared_matrix)

# numbers = [5, 10, 15, 20, 25, 30]

# del numbers[2:3]
# numbers.pop(1)

# print(numbers)

rohit = 'rohit kumar', 20, 'python', 'DSA'
name, age, language, purpose = rohit
print(name,age, language, purpose)

ages=10,20,30,40,50

first, *middle, last = ages
print(middle)