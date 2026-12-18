# infile = open("studentdata.txt", "r")
#
# for line in infile:
#     values = line.split()
#     name = values[0]
#     scores = values[1:]
#
#     total = 0
#     for score in scores:
#         total += int(score)
#     average = total / len(scores)
#     print(name,"average", average, min(scores), max(scores))
#
# infile.close()
#
# import turtle
# wn = turtle.Screen()
#
# turtle = turtle.Turtle()
# infile = open("mystery.txt", "r")
# turtle.color("black")
# turtle.fillcolor("green")
# turtle.begin_fill()
# for line in infile:
#     values = line.split()
#     if len(values) == 0:
#         continue
#     if values[0] == "UP":
#         turtle.penup()
#     elif values[0] == "DOWN":
#         turtle.pendown()
#     else:
#         x = (int(values[0]))
#         y = (int(values[1]))
#         turtle.goto(x, y)
# turtle.end_fill()
# wn.exitonclick()
# outfile = open('input.txt', 'w')
# for i in range(5):
#     num = input("Enter number" + str(i+1) + ": ")
#     outfile.write(num + "\n")
# outfile.close()
# infile = open('input.txt', 'r')
# total = 0
# for line in infile:
#     total = total + int(line)
# infile.close()

# def count_word(filename, target):
#     count = 0
#     infile = open('python_text.txt', 'r')
#     for line in infile:
#         for word in line.split():
#             word = word.strip("!'^+%&/()=?*>£#$½¾{[]}")
#             if word == target:
#                 count += 1
#     infile.close()
#     return count
# result = count_word("python.txt", "python.txt")
# print(result)

# infile = open("students.txt", "r")
# names = []
# for line in infile:
#     name = line.strip()
#     if name != "":
#         names.append(name)
# infile.close()
# names.sort()
# print(names)
#
# outfile = open("students_sorted.txt", "w")
# for name in names:
#     outfile.write(name + "\n")
# outfile.close()

# def remove_blank_lines(source, destination):
#     infile = open(source, 'r')
#     outfile = open( , 'w')
#     kept = 0
#     for line in infile:
#         if line.strip() != "":
#             kept = kept + 1
#             outfile.write(line)
#     infile.close()
#     outfile.close()
#     return kept
#
# lines_kept = remove_blank_lines("messy.txt", "clean.txt")
# print(lines_kept)

def filter_even(file):
    infile = open(file, 'r')
    for line in infile:
        if int(line) % 2 == 0:
            print(line)

filter_even("input.txt")