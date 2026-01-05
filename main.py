# #1
# #입력

# #처리
# name = "김동찬"

# #출력
# print(name)

# #2
# #입력

# #처리
# age = 27

# #출력
# print(age)


# #3
# #입력

# #처리
# first = "김"
# last = "동찬"
# full = first + last

# #출력
# print(full)


# #4
# #입력

# #처리
# age = 26
# next_year = age + 1

# #출력
# print(next_year)


# #5
# #입력

# #처리
# nickname = "김동찬"
# nickname = "공욱재"

# #출력
# print(nickname)


# #6
# #입력

# #처리
# original = "김동찬"
# copy= original

# #출력
# print(copy)


# #7
# #입력
# name = input()

# #처리

# #출력
# print(name)


# #8
# #입력
# name = input()
# age = input()

# #처리

# #출력
# print(name)
# print(age)


#9
#입력

#처리
# members = []

# #출력
# print(members)


#10
#입력

# #처리
# members = ["김동찬", "공욱재", "정승훈"]

# #출력
# print(members)


#11
#입력

#처리
# members = ["김동찬", "공욱재", "정승훈"]
# first = members[0]
# second = members[1]
# third = members[2]

# #출력
# print(first, second, third)


#12
#입력

# #처리
# members = ["김동찬", "공욱재", "정승훈"]
# last = members[-1]

# #출력
# print(last)


#13
#입력

# #처리
# members = ["김동찬", "공욱재", "정승훈"]
# count = len(members)

# #출력
# print(count)


#14
#입력

# #처리
# members = []
# members.append("김동찬")
# members.append("공욱재")

# #출력
# print(members)


#15
#입력

# #처리
# members = ["김동찬", "공욱재", "정승훈"]
# members[1] = "고경명"

# #출력
# print(members)


#16
#입력

#처리
# members = ["김동찬", "공욱재", "정승훈"]
# remove = members.pop(1)

# #출력
# print(remove)
# print(members)


#17
#입력

# #처리
# members = ["김동찬", "공욱재", "정승훈"]

# #출력
# for member in members:
#     print(member)


#18
#입력

# #처리
# numbers = range(3)

# #출력
# for num in numbers:
#     print(num)


#19
#입력

# #처리
# members = ["김동찬", "공욱재", "정승훈"]

# #출력
# for idx, member in enumerate(members):
#     print(idx, member)


#20
#입력

# #처리
# members = ["김동찬", "공욱재", "정승훈"]

# #출력
# for member in members:
#     if member == "김동찬":
#         print(member)
#     elif member == "정승훈":
#         print(member)


#21
#입력

#처리
# members = ["김동찬", "공욱재", "정승훈"]
# new_list = []
# for member in members:
#     new_list.append(member)

# #출력
# print(new_list)


#22
#입력

# #처리
# ages = [26, 27, 28]
# total = 0
# for age in ages:
#     total = total + age

# #출력
# print(total)


#23
# #입력
# name = input()

# #처리
# members = []
# members.append(name)

# #출력
# print(members)


#24
# #입력
# name1 = input()
# name2 = input()
# name3 = input()

# #처리
# members = []
# members.append(name1)
# members.append(name2)
# members.append(name3)

# #출력
# print(members)


#25
#입력
# name = input()

# #처리
# member = ["김동찬", "공욱재"]
# member.append(name)
# count = len(member)

# #출력
# print(count)


# #26
# #입력
# members = []
# for i in range(3):
#     name = input()
#     members.append(name)

# #처리

# #출력
# print(members)


#27
# #입력
# keword = input()

# #처리
# members = ["김동찬", "공욱재", "정승훈"]
# for member in members:
#     if member == keword:
#         print(member)

# #출력


#28
#입력
# members = ["김동찬", "공욱재", "정승훈"]
# target = members[1]

# #출력
# print(target)


# #29
# #입력
# idx = int(input())

# #처리
# members = ["김동찬", "공욱재", "정승훈"]
# target = members[idx]

# #출력
# print(target)


#30
#입력

#처리
members = ["김동찬", "공욱재", "정승훈"]

#출력
for idx, member in enumerate(members):
    print(idx, member)