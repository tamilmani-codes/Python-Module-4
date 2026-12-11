def merge(d1, d2):
  merged_dict = {**d1, **d2}
  return merged_dict


# Define two dictionaries with some key-value pairs
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"c": 30, "d": 4, "e": 5}

# Call the merge() function and print the merged dictionary
result = merge(dict1, dict2)
print("Merged Dictionary:", result)