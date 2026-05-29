def square_segments():
    squares = []

    for i in range(1,31):
        square = i * i
        if square <= 30:
            squares.append(square)

    first_five = squares[:5]
    last_five = squares[-5:]

    return first_five, last_five

first_five, last_five = square_segments()

print("First five squares:", first_five)
print("Last five squares:", last_five)  
