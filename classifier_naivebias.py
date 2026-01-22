import math
# Dataset (Buy Computer Example)
# Each record: [Age, Income, Student, Credit, Buy]
data = [
    ['<30', 'High',   'No',  'Fair',      'No'],
    ['<30', 'High',   'No',  'Excellent', 'No'],
    ['31-40', 'High', 'No',  'Fair',      'Yes'],
    ['>40', 'Medium', 'No',  'Fair',      'Yes'],
    ['>40', 'Low',    'Yes', 'Fair',      'Yes'],
    ['>40', 'Low',    'Yes', 'Excellent', 'No'],
    ['31-40', 'Low',  'Yes', 'Excellent', 'Yes'],
    ['<30', 'Medium', 'No',  'Fair',      'No'],
    ['<30', 'Low',    'Yes', 'Fair',      'Yes'],
    ['>40', 'Medium', 'Yes', 'Fair',      'Yes'],
    ['<30', 'Medium', 'Yes', 'Excellent', 'Yes'],
    ['31-40', 'Medium','No', 'Excellent', 'Yes'],
    ['31-40', 'High', 'Yes', 'Fair',      'Yes'],
    ['>40', 'Medium', 'No',  'Excellent', 'No']
]

def count_attribute(data, attr_index, attr_value, target):
    count = 0
    class_count = 0
    for row in data:
        if row[-1] == target:
            class_count += 1
            if row[attr_index] == attr_value:
                count += 1
    return count, class_count

test = ['<30', 'High', 'Yes', 'Fair']

classes = ['Yes', 'No']
posteriors = {}

for c in classes:
    prior = sum(1 for row in data if row[-1] == c) / len(data)
    prob = prior
    
    for i in range(4):
        count, class_total = count_attribute(data, i, test[i], c)
        if class_total == 0:
            cond = 0
        else:
            cond = count / class_total
        prob *= cond
    
    posteriors[c] = prob

print("Posterior Probabilities:")
for c, p in posteriors.items():
    print(f"P({c}|X) = {p:.6f}")

print("\nPrediction:", max(posteriors, key=posteriors.get))
