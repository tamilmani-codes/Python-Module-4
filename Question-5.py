def count_lines_not_starting_with_t():
  count = 0
  # Open the file story.txt in read mode
  with open("story.txt", "r") as file:
    for line in file:
      # Check if the first character of the line is not 'T'
      if not line.startswith("T"):
        count += 1
  print("Number of lines not starting with 'T':", count)


count_lines_not_starting_with_t()