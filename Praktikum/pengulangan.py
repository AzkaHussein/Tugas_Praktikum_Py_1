# Using Loops

# for with range
for i in range(5):
    print(i)

for i in range(5):
    print("Data science is easy!")

print(50*"=")

for i in range(1, 5, 2):
    print("Data science is easy!")

word = "I want to master data science"
for letter in word:
    print(letter)

# enumerate
for m, n in enumerate(word):
    print(f"Index {m}, {n}")

# backwards
for i in range(5, 1, -1):
    print("I want big data's")

# keyword control
for i in range(5):
    if i == 2:
        continue  # skip when i = 2
    if i == 4:
        break     # stop when i = 4
    print(i)

# while loop
count = 0
while count < 4:
    print("Keep the spirits up interns!")
    count += 1
