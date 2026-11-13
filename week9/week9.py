# def isLapYear(year):
#     if year % 400 == 0:
#         return True
#     elif year % 100 == 0:
#         return False
#     elif year % 4 == 0:
#         return True
#     else:
#         return False
#
# print(isLapYear(2028))
# sayi = int(input("Enter a number: "))
# for i in range(1, sayi+1):
#     print(i*(i+1)/2)
# def asal(sayi):
#     bolum = sayi/2 + 1
#     for i in range(2, bolum):
#         if(sayi % i == 0):
#             print(i)
#
# asal(6)

#
#
# def reverse(s):
#     result = ""
#     for char in s:
#         result = char + result
#     return result
#
# print(reverse("hello world"))
# def remove_all(sub, s):
#     return s.replace(sub, "")
#
# print(remove_all("an","banana"))
# def substitute(message, key):
#     alphabet = "abcçdefgğhıijklmnoöprsştuüvyz"
#     result = ""
#     for ch in message:
#         index = alphabet.find(ch.lower())
#         if index == -1:
#             result = result + ch
#         elif ch.isupper():
#             result = result + key(index).upper()
#         else:
#             result = result + key(index).lower()
# key = "emincanemincanemincanemincane"
# print(len(key))
# print(substitute("hello world", key))
# def remove_dups(s):
#     result = ""
#     for ch in s:
#         if ch not in result:
#             result += ch
#     return result
#
# print(remove_dups("emincan"))