radius = 24
print(radius)
print(type(radius))

radius2 = 24.5
print(radius2)
print(type(radius2))


person1 = "John"
print(person1)
print(type(person1))

is_active_customer = True
print(is_active_customer)
print(type(is_active_customer))

scores_cat = [22,15,14,27]
print(scores_cat)
print(type(scores_cat))

print(scores_cat[-1])

# tuple
scores_dog = (22,15,14,27)
print(scores_dog)
print(type(scores_dog))

# operations
print(len(scores_cat))

# addition
score1 = 22
score2 = 15
total_score = score1 + score2
print(total_score)

# subtraction
score_diff = score1 - score2
print(score_diff)

# multiplication
score_product = score1 * score2
print(score_product)

# power calcuation
# raise to 3
score_power = score1 ** 3
print(score_power)

# Modulus
print(7 % 2)


# comparison operators
print(score1 > score2)
print(score1 < score2)
print(score1 == score2)
print(score1 != score2)


# check input age if age >= 18:
age = 16
if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")