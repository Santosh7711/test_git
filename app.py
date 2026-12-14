# app.py - a tiny program we will use for the Git demo
name = "Git Class"                          # a variable holding text
print("Hello from", name)                   # print a greeting
numbers = [10, 20, 30, 40, 50]                  # a list of numbers
total = sum(numbers)                        # add all the numbers
average = total / len(numbers)              # calculate the average
print("Total:", total)                      # show the total
print("Average:", average)                  # show the average
for n in numbers:                           # loop over each number
    print("Number:", n)                     # print each number
print("Done by feature B")                   # last line