#Program1
people = [
    {"name": "user1", "age": 17},
    {"name": "user2", "age": 22},
    {"name": "user3", "age": 19},
    {"name": "user4", "age": 15}
]
# Filter out people under 18
adults = filter(lambda person: person['age'] >= 18, people)
# Map remaining people's names to a list
adult_names = list(map(lambda person: person['name'], adults))
print(adult_names)
#Program2
from functools import reduce
numbers = [2, 3, 4, 5]
# Use reduce with a lambda to multiply all numbers
product = reduce(lambda x, y: x * y, numbers)
print(product)
#program3
numbers = [1, 2, 3, 4, 5, 6]
# List comprehension with a lambda to check for even numbers
squares_of_evens = [x**2 for x in numbers if (lambda y: y % 2 == 0)(x)]
print(squares_of_evens)
#program4
is_number = lambda s: s.isdigit()
print(is_number("123"))
print(is_number("45a"))
#program5
import datetime
# Lambda function to extract year, month, day
extract_date = lambda dt: (dt.year, dt.month, dt.day)
# Get current date and time
current_datetime = datetime.datetime.now()
# Extract the date components
current_date = extract_date(current_datetime)
print(current_date)
#program6
from functools import reduce
fibonacci_series = lambda n: reduce(lambda a, _: a + [a[-1] + a[-2]], range(n - 2), [0, 1])[:n]
print(fibonacci_series(20))
