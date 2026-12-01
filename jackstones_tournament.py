score = []
choice = ""

for i in range(1,6):
    while True:
        scores = int(input(f"Enter Score {i}: "))
        if scores <= 10:
            score.append(scores)
            break

        else:
            print("Invalid score! Enter a score from 0 to 10.")

print(f"Original Scores: {score}")
backup_list = score.copy()
print(f"Backup successfully created.")

while choice != "12":
    choice = input("Enter your choice: ")
    if choice == "1":
        print(f"Current Scores: {score}")

    elif choice == "2":
        while True:
            new_score = int(input("Enter score to add: "))
            if new_score <= 10:
                score.append(new_score)
                print(f"Updated Scores: {score}")
                break

            else:
                print("Invalid score! Enter a score from 0 to 10.")

    elif choice == "3":
        while True:
            insert_score = int(input("Enter score to add: "))
            if insert_score <= 10:
                location = int(input("Enter valid index: "))
                score.insert(location, insert_score)
                print(f"Updated Scores: {score}")
                break

            else:
                print("Invalid score! Enter a score from 0 to 10.")

    elif choice == "4":
        remove_score = int(input("Enter score to remove: "))
        if remove_score in score:
            score.remove(remove_score)
            print(f"Updated Scores: {score}")

        else:
            print(f"Score '{remove_score}' not found.")

    elif choice == "5":
        if score:
            removed_score = score.pop()
            print(f"Removed Score: {removed_score}")
            print(f"Updated Scores: {score}")

        else:
            print(f"No score found.")

    elif choice == "6":
        search_score = int(input("Enter score to search: "))
        if search_score in score:
            count = score.count(search_score)
            index = score.index(search_score)
            print(f"Number of Occurrences: {count}")
            print(f"First Index: {index}")

        else:
            print(f"Score '{search_score}' not found.")

    elif choice == "7":
        print("===== SCORE STATISTICS =====")
        number_scores = len(score)
        total_score = sum(score)
        average_score = total_score / number_scores
        highest = max(score)
        lowest = min(score)
        print(f"Number of Scores: {number_scores}")
        print(f"Total Score: {total_score}")
        print(f"Average Score: {average_score}")
        print(f"Highest Score: {highest}")
        print(f"Lowest Score: {lowest}")

    elif choice == "8":
        print("[ A ] Ascending")
        print("[ D ] Descending")
        sorting_order = input("Enter sorting order: ")
        if sorting_order == "A":
            ascending = sorted(score)
            print(f"Sorted Scores: {ascending}")

        elif sorting_order == "D":
            descending = sorted(score, reverse=True)
            print(f"Sorted Scores: {descending}")

    elif choice == "9":
        score.reverse()
        print(f"Current Score: {score}")

    elif choice == "10":
        score.clear()
        print("All scores have been cleared.")
        print(f"Current Scores: {score}")

    elif choice == "11":
        score = backup_list.copy()
        print("Original scores successfully restored.")
        print(f"Current Scores: {score}")

print("Thank you for using the system!")