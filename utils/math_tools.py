def add(a, b):
    return a + b


def average(numbers):
    if len(numbers) == 0:
        raise ValueError("Cannot calculate average of an empty list")

    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    print("Math tools module executed directly")
    print("Addition:", add(10, 20))
    print("Average:", average([10, 20, 30]))


#__name__ == "__main__"-checks whether a Python file is executed directly or imported into another file.

#If executed directly, the code inside this block runs.

#If imported as a module, the code inside this block does not execute.