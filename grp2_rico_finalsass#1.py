# LIST
my_list = [3, 1, 5, 2]

# Add 1 new item
my_list.append(4)

# Remove 1 item
my_list.remove(1)

# Sort the list
my_list.sort()

print("Updated List:", my_list)


# TUPLE
my_tuple = (10, 20, 30)

# Try modifying one element
try:
    my_tuple[0] = 100
except TypeError as e:
    print("Error:", e)

print("Explanation: Tuples are immutable, so their elements cannot be changed.")


# SET
my_set = {1, 2, 3}

# Add a value
my_set.add(4)

# Remove a value
my_set.remove(2)

# Print updated set
print("Updated Set:", my_set)


# DICTIONARY
my_dict = {"name": "Lyka", "age": 19}

# Add new key "grade"
my_dict["grade"] = "12"

# Update age
my_dict["age"] = 20

# Print all keys
print("Dictionary Keys:", my_dict.keys())
You sent
