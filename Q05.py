# Q5. Demonstrate the use of valid and invalid Python identifiers.

import keyword

# Valid identifiers
name = "Amit"
_count = 10
marks1 = 85
total_marks = 450
print(name, _count, marks1, total_marks)

# Invalid identifiers are checked as strings, because using them
# as variable names would cause a syntax error
words = ["name", "_count", "marks1", "1marks", "total-marks", "my name", "class", "@value"]

for word in words:
    if word.isidentifier() and not keyword.iskeyword(word):
        print(word, "-> Valid identifier")
    else:
        print(word, "-> Invalid identifier")
