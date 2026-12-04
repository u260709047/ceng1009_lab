# def checkpalindrome(ls)
#     reversed_ls = []
#     for i in ls:
#         reversed_ls.insert(0,i)
#     if ls == reversed_ls:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# list = [1, 2, 3,]
#





# def secondlargest(lst):
#     largest = max(lst)
#     second = None
#     for number in lst:
#         if number != largest:
#             if second is None or number > second:
#                 second = number
#     return second
#
# list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(secondlargest(list))

def filter_range(lst):
    newlist = []
    for i in lst:
        if 50 >= i >= 10:
            newlist.append(i)
    return newlist
print(filter_range([1,2,3,4,31,50]))