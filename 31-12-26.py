# #Sets
# numbers = {1, 2, 3, 4, 5}

# # print(numbers[0])    #Sets can't be accesed with index
# # {1, 2, 3, 4, 5}

# duplicates_nums={1,2,3,4,4,4,5,5,6,6} #sets don't hold duplicates, it automatically removes duplicates from the set
# print(duplicates_nums)

# dict = {}  #empty curly braces means empty dictionary

# for num in numbers:
#     print(num)

# nums = {1,2,3}
# nums.add(4)

# print(nums)

# nums.remove(2)
# print(nums)

# nums1={1,2,3,4,5}
# nums2={3,4,5,6,7,8}

# # intersectin
# print(nums1 & nums2)

# # union
# print(nums1 | nums2)

# print(nums1 - nums2)
# print(nums2-nums1)

# print(nums1 ^ nums2)

# print(3 in nums1)
# print(10 in nums2)

# # Assignemnt1 : remove duplicates
# numbers = [1, 2, 2, 3, 4, 4, 5, 5, 6]

# nums_unique_set={x for x in numbers}

# day_1 = {"user1", "user2", "user3", "user4"}
# day_2 = {"user3", "user4", "user5", "user6"}

# print(day_1 | day_2)
# print(day_1 & day_2)

# #dsa challenge
# numsa = [1, 2, 3, 1, 4, 5, 2, 6]

# print(len(nums)==len({x for x in numsa}))

# data={
#     "name":"rohit",
#     10:232,
#     "age":12
# }

# print(data.get(10))

# print("age" in data)

# print(len(data))
# print(list(data))
# print(data.keys())
# print(data.values())

# student = dict(name='rohit',age=23)
# print(student)

# squares={
#     # x:x**2 for x in range(1,6),
#     i:i for i in range(1,10)
# }

# print(squares)

# rohit = {
#     'name':'rohit',
#     'age':20,
#     'course':'python'
# }

# print(rohit)

# rohit['city']='bhilai'
# print(rohit)

# words = ["apple", "banana", "apple", "orange", "banana", "apple"]

# count={}

# for word in words:
#     if word in count:
#         count[word]+=1
#     else:
#         count[word]=1
# print(count)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# num_dict={
#     x: x**2 for x in numbers
# }

# print(num_dict)

# nums = [1, 3, 2, 1, 4, 1, 3, 2, 1]
# count={}

# rohit = {
#     'name':'rohit',
#     'age':20,
#     'course':'python'
# }

# for key, value in rohit.items():
#     print(key,value)

# a=[1,2,3]
# b=['a','b','c']

# print(list(zip(a,b)))
