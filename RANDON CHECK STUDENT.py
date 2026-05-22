import random
import csv

# Student list: (First Name, Last Name, Student Number)
students = [
    ("Ali", "Yilmaz", 101),
    ("Ayse", "Kaya", 102),
    ("Mehmet", "Demir", 103),
    ("Fatma", "Celik", 104),
    ("Ahmet", "Kara", 105),
    ("Zeynep", "Sahin", 106)
]

# Function to assign 3 peer reviews to each student
def assign_peer_reviews(students, num_reviews=3):
    assignments = {}
    student_ids = [student[2] for student in students]  # Get student numbers

    for student in students:
        reviewer_id = student[2]
        # Exclude the student's own assignment from the review list
        possible_reviews = [sid for sid in student_ids if sid != reviewer_id]
        # Randomly select 3 different assignments to review
        assigned_reviews = random.sample(possible_reviews, num_reviews)
        assignments[reviewer_id] = assigned_reviews

    return assignments

# Perform the assignment
peer_reviews = assign_peer_reviews(students)

# Function to write peer reviews to a CSV file
def write_to_csv(students, peer_reviews, filename="peer_reviews.csv"):
    # CSV headers
    headers = ['Student Number', 'Peer Review 1', 'Grade 1', 'Peer Review 2', 'Grade 2', 'Peer Review 3', 'Grade 3']

    # Create the CSV file
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(headers)

        # Write rows for each student
        for student in students:
            student_number = student[2]
            reviews = peer_reviews[student_number]
            # Grade columns will be empty
            row = [student_number, reviews[0], '', reviews[1], '', reviews[2], '']
            writer.writerow(row)

# Write to the CSV file
write_to_csv(students, peer_reviews)
# Save the file in a specific directory (e.g., on Desktop)
write_to_csv(students, peer_reviews, filename="/Users/YourUsername/Desktop/peer_reviews.csv")


print(f"Peer review assignments and empty grades written to 'peer_reviews.csv'.")
