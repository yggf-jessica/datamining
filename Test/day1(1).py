import numpy as np 
dataset_filename="Ch1_affinity_dataset.txt"
x =np.loadtxt(dataset_filename)
print(x)
print(x[1:3,2:4])

total =0
for sample in x:
    if sample[4]==1:
        total+=1
print(f"number of apple purchase ={total}")

from collections import defaultdict
valid_rules = defaultdict(int)
invalid_rules = defaultdict(int)
num_occurances = defaultdict(int)

rule_valid=0
rule_invalid=0
for sample in x:
    if sample[0] == 1:
        if sample[3] == 1:
            rule_valid +=1
        else:
            rule_invalid+=1
print(f'rule valid = {rule_valid}')
print(f'rule invalid = {rule_invalid}')

support = valid_rules
confidence=defaultdict(float)
for premise, conclusion in valid_rules.keys():
    rule=(premise, conclusion)
    confidence[rule] = valid_rules[rule]/num_occurances[premise]