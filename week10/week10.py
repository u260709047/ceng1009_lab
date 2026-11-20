# mylist = [76, "hello", True]
#
# print(mylist)
# mylist.append("apple")
# mylist.append("76")
#
# mylist.insert(0, 99)
# print(mylist)
#
# print(mylist.index("hello"))
#
# print(mylist.count("76"))
# mylist.remove("76")
# print(mylist)
#
# mylist.pop(mylist.index(True))
#
# list = [2, 3, 4]
#
# def sum_of_squares(sayi, sonuc):
#     for i in sayi:
#         sonuc = sonuc + i ** 2
#     print(sonuc)
#
# #
# # sum_of_squares(list, 0)
# liste = [1,2,3,4,5,6,7,8,9,10]
# def sumeven(sayi, sonuc):
#     for i in sayi:
#         if i % 2 == 0:
#             sonuc = sonuc + i
#     print(sonuc)
#
# sumeven(liste,0)
#
# def count_five_letter(words):
#     counter = 0
#     for word in words:
#         if len(word) == 5:
#             counter += 1
#     return counter
#
# print(count_five_letter(['hello', 'world', 'world', 'world', 'world', "ali"]))
#
# def sum_until_even(num_list):
#     total = 0
#     for num in num_list:
#         if num % 2 == 0:
#             break
#         total += num
#     return total
# print(sum_until_even([1, 3, 4, 5, 6, 7]))
#
# def until_sam(list):
#     a = 0
#     for i in list:
#         if i == "Sam":
#             a += 1
#             return a
#             break
#         else:
#          a += 1
# list = ["ahmet", "mehmet", "Sam", "ben"]
#
# print(until_sam(list))

# def replace(s, old, new):
#     pieces = s.split(old)
#     print(pieces)
#     print(new.join(pieces))
#     return new.join(pieces)
#
# def test(actual, expected):
#     if actual == expected:
#         print("PASSED")
#     else:
#         print("NOT PASSED")
#
# test(replace("Missisipi", "i", "I"))

def max(list, sonuc):
    for i in list:
        if i > sonuc:
            sonuc = i
    print(sonuc)
liste = [-2, -4, -1, -5]
max(liste, 0)