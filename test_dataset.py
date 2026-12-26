from research_and_analyst.evaluation.dataset_loader import (
    load_dataset
)

dataset = load_dataset()

print("Total test cases:", len(dataset))

for item in dataset:
    print(item["id"], item["question"])