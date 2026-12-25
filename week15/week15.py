    # try:
    #     print("basliyo")
    #     result = a/b
    #     print("result", result)
    # except ZeroDivisionError:
    #     print("division by zero")
    # print("program finished")
    # def readposint():
    #     while True:
    #         text = input("enter a postitive intger")
    #         try:
    #             n = int(text)
    #             if n > 0:
    #                 return n
    #             else:
    #                 print("this number is not positive")
    #         except ValueError:
    #             print("this number is not an integer")
    # number = readposint()
    # print(number)
    # def calculate(text):
    #     parts = text.split()
    #     if len(parts) != 3:
    #         return "wrong expression"
    #     op = parts[1]
    #     try:
    #         a = float(parts[0])
    #         b = float(parts[2])
    #         if op == "+":
    #             return a + b
    #         elif op == "-":
    #             return a - b
    #         elif op == "*":
    #             return a * b
    #         elif op == "/":
    #             return a / b
    #         else:
    #             return "wrong operator"
    #     except ValueError:
    #         return "not a number"
    #     except ZeroDivisionError:
    #         return "You cannot divide by zero"
    #
    # while True:
    #     text = input("Operation(to quit press q): ")
    #     if text == "q":
    #         break
    #     print(calculate(text))
    # def process(data, index):
    #     try:
    #         value = data[index]
    #         result = 100/value
    #     except IndexError:
    #         print("Index out of range")
    #     except ZeroDivisionError:
    #         print("you can't divide by zero")
    #     else:
    #         print(result)
    #     finally:
    #         print("closing")
    # nums = [4, 0, 5]
    # process(nums, 0)
    # process(nums, 1)
    # process(nums, 7)
prices = {"elma": 10, "muz": 15, "armut":20}
cart = {"elma":"3","muz":"iki","kiraz":"2", "armut":"1"}

def totalCost(prices, cart):
    total = 0
    for item in cart:
        try
            quantity = int(cart[item])
            total += prices[item] * quantity
        except ValueError:
            print("Please enter a valid cart item")