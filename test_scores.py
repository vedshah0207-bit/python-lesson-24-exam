test_scores = {"Ved": 100, "Bob": 89, "Frank": 13, "Spongebob": 98, "Patrick": 2}
scores_test = {100: "Ved", 89: "Bob", 13: "Frank", 98: "Spongebob", 2: "Patrick"}

#average finder
average = (test_scores["Ved"] + test_scores["Bob"] + test_scores["Frank"] + test_scores["Spongebob"] + test_scores["Patrick"]) / 5
print("Average score:", average)
print()

#max
max_score = (max(test_scores["Ved"], test_scores["Bob"], test_scores["Frank"], test_scores["Spongebob"], test_scores["Patrick"]))
print("Max Score:", max_score)
print("High Scorer:", scores_test[max_score])
print()

#min
min_score = (min(test_scores["Ved"], test_scores["Bob"], test_scores["Frank"], test_scores["Spongebob"], test_scores["Patrick"]))
print("Min Score:", min_score)
print("Low Scorer:", scores_test[min_score])
print()

#score finder
name = input("Whose score do you want to search. ")
print(test_scores.get(name, "Invalid name"))

