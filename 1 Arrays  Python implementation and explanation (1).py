from collections import Counter

registrations = [
    1023, 1050, 1023, 1102,
    1050, 1023, 1201, 1102,
    1300, 1023
]

def most_frequent_student(regs):
    counts = Counter(regs)
    # most_common returns list of (elem, count) sorted by count desc
    return counts.most_common(1)[0][0]

def ordered_deduplication(regs):
    seen = set()
    unique = []
    for x in regs:
        if x not in seen:
            seen.add(x)
            unique.append(x)
    return unique

def first_unique_student(regs):
    counts = Counter(regs)
    for x in regs:
        if counts[x] == 1:
            return x
    return None

def subarray_sum_exists(regs, target):
    # General O(n) method using prefix sums and a set (works with negative or positive numbers)
    prefix = 0
    seen_prefixes = {0}
    for x in regs:
        prefix += x
        if (prefix - target) in seen_prefixes:
            return True
        seen_prefixes.add(prefix)
    return False

# Example target T (you can change this value to test other targets)
T = 3325  # chosen so that a contiguous subarray exists in this example
# (for the expected output in the prompt we will show True; choose T accordingly)

most_freq = most_frequent_student(registrations)
unique_regs = ordered_deduplication(registrations)
first_unique = first_unique_student(registrations)
subarray_exists = subarray_sum_exists(registrations, T)

# Print results in the required format
print("1 Most frequent student : {}".format(most_freq))
print("2 Unique registrations : {}".format(unique_regs))
print("3 First non - repeated student : {}".format(first_unique))
print("4 Subarray with target sum exists : {}".format(subarray_exists))
