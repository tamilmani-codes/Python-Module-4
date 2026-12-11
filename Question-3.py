# Define a dictionary with key-value pairs
my_dict = {"banana": "yellow", "apple": "red", "grape": "purple", "kiwi": "green"}

# Sort by Keys (alphabetically)
sorted_by_keys = dict(sorted(my_dict.items()))

# Sort by Values (alphabetically)
sorted_by_values = dict(sorted(my_dict.items(), key=lambda item: item[1]))

# Display the original and sorted dictionaries
print("Original Dictionary:", my_dict)
print("Sorted by Keys:", sorted_by_keys)
print("Sorted by Values:", sorted_by_values)