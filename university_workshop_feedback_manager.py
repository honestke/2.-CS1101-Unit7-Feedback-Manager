# University Workshop Feedback Manager
# CS 1101 - Programming Fundamentals
# Unit 7 Assignment

# QUESTION 1: STRING MANIPULATION
raw_feedback = " THE SPEAKER WAS GREAT but THE ROOM WAS COLD "

cleaned_feedback = raw_feedback.strip()
cleaned_feedback = cleaned_feedback.lower()
cleaned_feedback = cleaned_feedback.replace("speaker", "presenter")
cleaned_feedback = " ".join(cleaned_feedback.split())
cleaned_feedback = cleaned_feedback.title()

print(f"Cleaned feedback: {cleaned_feedback}")


# QUESTION 2: WRITING, READING, AND APPENDING FEEDBACK
feedback_list = [
    cleaned_feedback,
    "The Slides Were Clear And Helpful",
    "The Session Was Informative And Well Organized"
]

# Write the initial feedback entries to feedback.txt.
with open("feedback.txt", "w", encoding="utf-8") as feedback_file:
    for message in feedback_list:
        feedback_file.write(message + "\n")

# Read and display the initial feedback.
print("\nInitial feedback:")
with open("feedback.txt", "r", encoding="utf-8") as feedback_file:
    for line in feedback_file:
        print(line.strip())

# Append one additional feedback entry.
new_feedback = (
    "The Presenter Answered Questions Very Well "
    "And The Examples Were Great"
)

with open("feedback.txt", "a", encoding="utf-8") as feedback_file:
    feedback_file.write(new_feedback + "\n")

# Read and display all feedback after appending.
print("\nUpdated feedback:")
with open("feedback.txt", "r", encoding="utf-8") as feedback_file:
    for line in feedback_file:
        print(line.strip())


# QUESTION 3: EXCEPTION HANDLING
print("\nReading feedback with exception handling:")

try:
    with open("feedback.txt", "r", encoding="utf-8") as feedback_file:
        for line in feedback_file:
            print(line.strip())

except FileNotFoundError:
    print("File not found. Please create feedback.txt first.")

except PermissionError:
    print("Permission denied. Close the file and try again.")

finally:
    print("Operation completed.")


# QUESTION 4: FEEDBACK SUMMARY
try:
    with open("feedback.txt", "r", encoding="utf-8") as feedback_file:
        all_feedback = feedback_file.readlines()

    total_feedback = len(all_feedback)

    # Count entries containing the exact word "great", ignoring case.
    great_mentions = sum(
        1 for line in all_feedback
        if "great" in line.lower().split()
    )

    summary = (
        "=== Workshop Feedback Summary ===\n"
        f"Total Feedback: {total_feedback}\n"
        f"Mentions of 'Great': {great_mentions}\n"
    )

    # Save the summary to summary.txt.
    with open("summary.txt", "w", encoding="utf-8") as summary_file:
        summary_file.write(summary)

    # Display the same summary in the console.
    print("\n" + summary)

except FileNotFoundError:
    print("File not found. Please create feedback.txt first.")

except PermissionError:
    print("Permission denied. Close the file and try again.")
