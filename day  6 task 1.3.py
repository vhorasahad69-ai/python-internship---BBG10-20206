def make_conuter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter

counter1 = make_conuter()
counter2 = make_conuter()

counter1()
counter1()
counter1()

counter2()
counter2()

print("Counter 1:", counter1())
print("Counter 2:", counter2())