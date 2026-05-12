def check(u):
    if type(u) != str:
        return False

    if u.startswith("http://"):
        r = u[7:]
    elif u.startswith("https://"):
        r = u[8:]
    else:
        return False

    if len(r) == 0:
        return False

    p = r.find("/")

    if p == -1:
        d = r
    else:
        d = r[:p]

    if "." not in d:
        return False

    parts = d.split(".")

    for part in parts:
        if len(part) == 0:
            return False

        for c in part:
            if not (c.isalnum() or c == "-"):
                return False

    return True


print(check("https://google.com"))
print((3+10**2/2) or 70.0)

import random

random_numbers = []

# make a list with 10 random numbers from 1 to 100
for i in range(10):
  random_numbers.append(random.randint(1, 100))

# go through the list so we can change the numbers
for i in range(len(random_numbers)):

  # if the number is bigger than 80, make it negative
  if random_numbers[i] > 80:
    random_numbers[i] = -random_numbers[i]

  # if the number is smaller than 40, replace it with sum of digits
  elif random_numbers[i] < 40:
    n = random_numbers[i]
    total = 0

    # add each digit to total
    while n > 0:
      total = total + (n % 10) # take last digit
      n = n // 10       # remove last digit

    random_numbers[i] = total

# print the final list
print(random_numbers)
print((3+10**2/2) or 70.0)
def days(b):

  parts = b.split("-")

  year = int(parts[2])

  current = 2026

  full = current - year - 1

  total = full * 365

  return total
def longest_word(name):

  f = open(name, "r")

  longest = ""

  for line in f:
    words = line.split()

    for w in words:
      if w.endswith("al"):
        if len(w) > len(longest):
          longest = w

  f.close()

  return longest


