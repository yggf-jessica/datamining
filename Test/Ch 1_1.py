from collections import defaultdict

import numpy as np

dataset_filename = "Ch1_AffinityDataset_BreadMilkCheeseBananaApple.txt"
import os
print(os.listdir("."))
X = np.loadtxt(dataset_filename)
print(X[1:4,1])

Bread_purchase = 0
for sample in X:
    if sample[0] == 1: #bread in the first pourchase in the datset
        Bread_purchase += 1
print("{0} people bought Bread".format(Bread_purchase))
print("_______________________________________________")

from collections import defaultdict

print("Milk and Bread")
valid = 0
invalid = 0
valid_rules = defaultdict(int)
invalid_rules = defaultdict(int)
num_occ = defaultdict(int)

for sample in X:
    if sample[0] == 1:  # person bought bread
        if sample[1] == 1:  # also bought milk
            valid += 1
        else:
            invalid += 1  # bought bread but not milk

total_rule = valid + invalid

# Avoid division by zero
if total_rule > 0:
    confidence = valid / total_rule
else:
    confidence = 0

print(f"{valid} cases of the rule being valid were discovered.")
print(f"{invalid} cases of the rule being invalid were discovered.")
print(f"{total_rule} total cases considered.")
print(f"Confidence: {confidence:.2f}")
   
print("__________________________________________")
print("Bread and Cheese")
vaild = 0
invaild = 0
for sample in X:
    if sample[0] == 1: #person brought bread 
        if sample[2]:
            vaild += 1
        else:
            invaild += 1
            #brought both bread and not cheese
total_rule = vaild + invaild

# Avoid division by zero
if total_rule > 0:
    confidence = valid / total_rule
else:
    confidence = 0

print("{0} cases of the rule being vaild were discovered".format(vaild))
print("{0} cases of the rule being vaild were discovered".format(invaild))
print("{0} Total".format(total_rule))
print(f"Confidence: {confidence:.2f}")
print("__________________________________________")



