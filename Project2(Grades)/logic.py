import csv
import os

GRADES_FILE = "grades.csv"

def validate_name(name: str) -> bool:
    """
    Checks whether the student name is not empty.
    Args:
        name: The student's name.
    Returns:
        True if the name is valid, otherwise False.
    """
    return bool(name.strip())

def validate_attempts(attempts: int) -> bool:
    """
    Checks whether the number of attempts is between 1 and 4.
    Args:
        attempts: Number of score attempts.
    Returns:
        True if attempts are valid, otherwise False.
    """
    return 1 <= attempts <= 4

def validate_scores(scores: list[int]) -> bool:
    """
    Checks whether scores are present and between 0 and 100.
    Args:
        scores: A list of student scores.
    Returns:
        True if all scores are valid, otherwise False.
    """
    return (
        1 <= len(scores) <= 4
        and all(0 <= score <= 100 for score in scores))
def calculate_final(scores: list[int]) -> int:
    """
    Calculates the student's final score using the highest attempt.
    Args:
        scores: A list of student scores.
    Returns:
        The highest score.
    """
    if not validate_scores(scores):
        raise ValueError("Scores must contain between 1 and 4 valid scores.")
    return max(scores)

def grade(score: int) -> str:
    """
    Determines a student's letter grade using a standard
    0-100 grading scale.
    Args:
        score: The student's final score.
    Returns:
        The student's letter grade.
    """
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def record_student(name: str, scores: list[int], letter_grade: str) -> None:
    """
    Saves student information and scores to a CSV file.
    Args:
        name: The student's name.
        scores: The student's attempts.
        letter_grade: The student's score as a letter grade.
    Returns:
        None
    """
    if not validate_name(name):
        raise ValueError("Student name cannot be empty.")

    if not validate_scores(scores):
        raise ValueError("Please provide between 1 and 4 valid scores.")

    final_score = calculate_final(scores)

    file_exists = os.path.exists(GRADES_FILE)

    with open(GRADES_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(GRADES_FILE) == 0:
            writer.writerow([
                "Name", "Score 1", "Score 2",
                "Score 3", "Score 4", "Final",
                "Letter Grade"
            ])

        "chatgpt helped with making the padded scores"

        padded_scores = scores + ["0"] * (4 - len(scores))

        writer.writerow([
            name,
            *padded_scores,
            final_score,
            letter_grade
        ])


def get_students() -> list[list[str]]:
    """
    Retrieves all student records from the CSV file.
    Returns:
        A list containing student records.
    """
    if not os.path.exists(GRADES_FILE):
        return []

    with open(GRADES_FILE, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)
        return list(reader)

