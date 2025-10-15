# Program to create a list of square values and separate odd and even squares

# take input from user
start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

# create a list of squares using list comprehension
squares = [x**2 for x in range(start, end + 1)]
print("List of squares:", squares)

# separate even and odd squares
even_squares = [num for num in squares if num % 2 == 0]
odd_squares = [num for num in squares if num % 2 != 0]

# display results
print("Even squares:", even_squares)
print("Odd squares:", odd_squares)
