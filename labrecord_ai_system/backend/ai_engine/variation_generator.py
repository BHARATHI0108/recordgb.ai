import random

def generate_variation():

    data = [
        {"input1": 10, "input2": 20},
        {"input1": 5, "input2": 15},
        {"input1": 7, "input2": 30}
    ]

    return random.choice(data)