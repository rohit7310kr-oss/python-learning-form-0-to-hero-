# Mini-challenge
# marks=[78,85,92,67,88]
# name="Rohit"

# total_marks=0
# count=0
# highest=0
# while count <= 4:
#     print(marks[count]) 
#     total_marks=total_marks + marks[count]
#     if(marks[count] > highest):
#         highest = marks[count]
#     count = count + 1

# average_marks=total_marks/len(marks)
# print(f"Total Marks= {total_marks}")
# print(f"Highest Mark= {highest}")
# print(f"Average Makrs= {average_marks}")
# print("Reversed student name =" + name[::-1])


#************************ Second-highest mark finder
# marks = [78, 85, 92, 67, 88]
# marks = [78, 85, 92, 67, 88]
# marks = [92, 92, 88, 85, 67]
# marks = [-10, -5, -20]
# # marks = [92, 92, 92]
# # marks = [-10, -5, -20]

# highest=marks[0]
# second_highest=marks[0]

# count = 0
# while count < len(marks):
#     if(marks[count] > highest):
#         highest = marks[count]
#     count += 1

# count_secondary=0
# while count_secondary < len(marks):
#     if marks[count_secondary] > second_highest and marks[count_secondary] < highest :
#         second_highest = marks[count_secondary]
#     count_secondary += 1

# print(highest)
# print(second_highest)

# if highest == second_highest:
#     print('No second highest')

# for i in range(7,18,3):
#     print(i)

# ********* For loop assignment
# for i in range(0,50,2):
#     print(i) 

# for j in range(30):
#     if j%3==0:
#         continue
#     print(j)

# numbers = [12, 45, 23, 67, 89, 34, 56]
# for num in numbers:
#     if num == 67:
#         print('67 found')
#         break
# else:
#     print('67 not found')

nums=[1,2,3,4]
result=[]
for i, num in enumerate(nums):
    i+=1
    print(i,num)
    iterable=nums[0: i]
    print(iterable)
    result.append(sum(iterable))

print(result)