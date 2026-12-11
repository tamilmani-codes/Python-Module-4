# Define a list with some integer elements
list1 = [10, 20, 30, 40, 50]

try:
  # Attempt to access an index that is out of range
  element = list1[5]
  print("Element at index 5:", element)
except IndexError:
  # Catch the error and print a custom message
  print("You're out of list range")