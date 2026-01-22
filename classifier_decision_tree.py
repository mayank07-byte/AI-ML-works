import math

def calculate_entropy(yes, no):
    total = yes + no
    if yes == 0 or no == 0:
        return 0
    p_yes = yes / total
    p_no = no / total
    return - (p_yes * math.log2(p_yes)) - (p_no * math.log2(p_no))

info_d = calculate_entropy(9, 5)
print(f"Global Entropy (Info(D)) = {info_d:.3f}\n")


entropy_age_less30 = calculate_entropy(2, 3)
entropy_age_31_40 = calculate_entropy(4, 0)
entropy_age_gt40 = calculate_entropy(3, 2)

info_age_d = (5/14) * entropy_age_less30 + (4/14) * entropy_age_31_40 + (5/14) * entropy_age_gt40
gain_age = info_d - info_age_d
print(f"Gain(age) = {info_d:.3f} - {info_age_d:.3f} = {gain_age:.3f}")

entropy_income_high = calculate_entropy(2, 2)
entropy_income_medium = calculate_entropy(4, 2)
entropy_income_low = calculate_entropy(3, 1)

info_income_d = (4/14) * entropy_income_high + (6/14) * entropy_income_medium + (4/14) * entropy_income_low
gain_income = info_d - info_income_d
print(f"Gain(income) = {info_d:.3f} - {info_income_d:.3f} = {gain_income:.3f}")

entropy_student_no = calculate_entropy(3, 4)
entropy_student_yes = calculate_entropy(6, 1)

info_student_d = (7/14) * entropy_student_no + (7/14) * entropy_student_yes
gain_student = info_d - info_student_d
print(f"Gain(student) = {info_d:.3f} - {info_student_d:.3f} = {gain_student:.3f}")

entropy_credit_fair = calculate_entropy(6, 2)
entropy_credit_excellent = calculate_entropy(3, 3)

info_credit_d = (8/14) * entropy_credit_fair + (6/14) * entropy_credit_excellent
gain_credit = info_d - info_credit_d
print(f"Gain(credit_rating) = {info_d:.3f} - {info_credit_d:.3f} = {gain_credit:.3f}")