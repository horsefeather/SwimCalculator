import enum

# class PoolDistanceType(enum.Enum):
#     LCM = 0
#     SCY = 1
#     SCM = 2

# def betterinput(prompt: str, validChecker):
#     inputGood = False
#     while not inputGood:
#         newInput = input(prompt)
#         if validChecker(newInput):
#             inputGood = True
#         else:
#             print("Invalid Input!")
#     return newInput


# betterinput("Please input my thing: ", lambda checkedInput: checkedInput in [e.name for e in PoolDistanceType])











# POOL_DISTANCE_TYPE = ["LCM", "SCY", "SCM"]

# def betterinput(prompt: str, validChecker):
#     inputGood = False
#     while not inputGood:
#         newInput = input(prompt)
#         if validChecker(newInput):
#             inputGood = True
#         else:
#             print("Invalid Input!")
#     return newInput


# betterinput("Please input my thing: ", lambda checkedInput: checkedInput in POOL_DISTANCE_TYPE)








POOL_DISTANCE_TYPE = ["LCM", "SCY", "SCM"]

def betterinput(prompt: str, validChecker):
    inputGood = False
    while not inputGood:
        newInput = input(prompt)
        if validChecker(newInput):
            inputGood = True
        else:
            print("Invalid Input!")
    return newInput


def isInputPDT(checkedInput: str):
    return checkedInput in POOL_DISTANCE_TYPE

def isInputInt(checkInput: str):
    try:
        int(checkInput)
    except Exception as e:
        return False
    return True

print(betterinput("Please input my thing if it is a pool dist type: ", isInputPDT))
print(betterinput("Please input my thing if it is an int: ", isInputInt))