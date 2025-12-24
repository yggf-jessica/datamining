import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Load dataset
dataset = load_iris()
x = dataset.data
y = dataset.target

headers = dataset.feature_names
labels = dataset.target_names

plt.figure(figsize=(7, 5))

# Loop over each class
for i, label in enumerate(labels):
    plt.scatter(
        x[y == i, 0],   # use x, not data
        x[y == i, 1],   # and separate arguments with commas
        label=label     # label should be the single class label, not the list
    )

#figure1
plt.xlabel("Sepal length (cm)")
plt.ylabel("Sepal width (cm)")
plt.title("Iris: Sepal length vs width by class")
plt.legend()
plt.grid()
plt.show()
