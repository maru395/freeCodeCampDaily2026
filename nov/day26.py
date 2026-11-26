def is_fizz_buzz(sequence):
    for i, element in enumerate(sequence):
        if (i + 1) % 3 == 0 and (i + 1) % 5 == 0:
            if element != "FizzBuzz":
                return False
        elif (i + 1) % 3 == 0:
            if element != "Fizz":
                return False
        elif (i + 1) % 5 == 0:
            if element != "Buzz":
                return False
        else:
            if (i + 1) != element:
                return False
    return True
    
