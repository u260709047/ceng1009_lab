# ages = {"Ayşe":20, "Fatma":19, "Ali":25, "Can":30}
# for key in ages.items():
#     print(key)
#
# fruits = ["elma", "armut", "elma", "çilek", "kivi", "muz", "elma", "muz"]
# counts = {}
# for fruit in fruits:
#     if fruit in counts:
#         counts[fruit] += 1
#     else:
##         counts[fruit] = 1
#
# print(counts)
# string = "hiS is String with Upper and lower case Letters"
# counts = {}
# alphabet = "abcçdefghijklmnoöprsştuüvyz"
# for i in range(len(string)):
#     if string[i] in alphabet:
#         if string[i] in counts:
#             counts[string[i]] += 1
#         else:
#             counts[string[i]] = 1
# print(counts)
#
# print(sorted(counts))
# def lettertable(letter):
#     print(letter, counts[letter])
#
# lettertable(counts)
# def add_fruit(inventory, fruit, quantity):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# inventory = {}
# add_fruit(inventory, "banana", 1)
# print(inventory)

# def translator(sentence):
#     pirate = {"sir": "matey", "hotel": "fleabag inn", "student": "swabbie", "boy": "matey", "madam": "proud beauty", "proffesor": "foul blaggard", "hello": "avast",
#               "students": "swabbies"}
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
# print(translator("hello there students"))
def average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)

def getGrade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

def topStudent(grades):
    best = None
    for name in grades:
        if best == none or average(grades[name]) > average(grades[best]):
            best = name
    return best

def reportCard(grades):
    for name in grades:
        avg = average(grades[name])
        print(name, round(avg, 1), getGrade(avg))
grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
 "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}

reportCard(grades)
print(topStudent(grades))