# # n = 5 
# # for i in range(n): 
# #     for j in range(n - i - 1): 
# #         print(" ", end="") 
# #     for k in range(2 * i + 1): 
# #         print("*", end="") 
# #     print()


# # ight angle triangle r
# n = 5
# for i in range(n): 
#     for j in range(i,n): 
#         print("*", end="") 
#     print()

# n = 5
# for i in range(n): 
#     for j in range(i,n): 
#         print(" ", end=" ") 
#     for j in range(i + 1): 
#         print("*", end=" ")
#     print()

# n = 5
# for i in range(n): 
#     for j in range(i,n): 
#         print(" ", end=" ") 
#     for j in range(i - 1): 
#         print("*", end=" ")
#     print()

# def calc_sum(a,b,c):
#     return a + b + c

# sum = calc_sum(1,2,3)
# print(sum)


# def calc_mul(a,b,c):
#     return a * b * c

# mul = calc_mul(1,2,3)
# print(mul)  


# def calc_avg(a,b,c):
#     sum = (a + b + c) 
#     avg = sum / 3
#     print(avg)
#     return avg

# calc_avg(1,2,3)
# calc_avg(4,5,6)
# calc_avg(7,8,9)


# nums = [1, 2, 3, 4, 5, 2, 4]
# nums.append(8)
# print(nums)

# nums = [1, 2, 3, 4, 5]
# nums.insert(4,7)
# print(nums) 

# def intro(name, age):
#     print(f"{name} is {age} years old")

# intro("sharique", 20)

# def function_name(*xyz):
#     for item in xyz:
#         print(item)

# names = ("sharique", "ali", "ahmed", "khan", "hamza")
# print(function_name(*names))

# def show_person(name, age):
#     print(f"{name} is {age} years old")

# show_person("sharique", 20)
# show_person("ali", 25)


# def show_arguments(*args , normal):
#     print(normal)
#     for argument in args:
#         print(argument)
# normal="hello i am a learner"

# show_arguments("sharique", 20, "student", "male", normal=normal)

# x=int(input("enter a number"))
# check= lambda x: "even" if x%2==0 else "odd"
# print(check(x))

# check = lambda a,b:"a is greater" if a>b else "b is greater"
# print(check(50,30))


# add = lambda a,b: a+b
# print(add(30,45))


student = {
    "name": "Sharique",
    "age": 20,
    "state": "Bihar",
    "city": "Patna",
    "cource": "Ai/ml",
    "programing": "python",
}
print(student)


