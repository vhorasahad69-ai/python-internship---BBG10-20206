def access_list(my_list, index):
    try:
        return my_list[index]
    except IndexError:
        return None

print("\n2. List Access")
print(access_list([10, 20, 30], 1))
print(access_list([10, 20, 30], 5))