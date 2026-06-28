registrations = [1023, 1050, 1023, 1102, 1050, 1023, 1201, 1102, 1300, 1023]
target = 3175

# 1. Most Frequent Registrant - O(n) time, O(k) space
def most_frequent_registrant(reg_list):
    freq = {}
    for student_id in reg_list:
        freq[student_id] = freq.get(student_id, 0) + 1
    return max(freq, key=freq.get)

# 2. Ordered Deduplication - O(n) time, O(k) space
def ordered_deduplication(reg_list):
    seen = set()
    result = []
    for student_id in reg_list:
        if student_id not in seen:
            seen.add(student_id)
            result.append(student_id)
    return result

# 3. First Unique Student - O(n) time, O(k) space
def first_unique_student(reg_list):
    freq = {}
    for student_id in reg_list:
        freq[student_id] = freq.get(student_id, 0) + 1
    for student_id in reg_list:
        if freq[student_id] == 1:
            return student_id
    return None

# 4. Contiguous Subarray Sum - O(n) time, O(1) space
def has_contiguous_sum(reg_list, target):
    start = 0
    current_sum = 0
    for end in range(len(reg_list)):
        current_sum += reg_list[end]
        while current_sum > target and start < end:
            current_sum -= reg_list[start]
            start += 1
        if current_sum == target:
            return True
    return False

# Print in required format
print("Most frequent student:", most_frequent_registrant(registrations))
print("Unique registrations:", ordered_deduplication(registrations))
print("First non-repeated student:", first_unique_student(registrations))
print("Subarray with target sum exists:", has_contiguous_sum(registrations, target))