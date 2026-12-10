
"""
GUI for the Grades Application.
Loads the window designed in Qt Designer and handles user interaction.
"""

from PyQt6 import uic
from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QSpinBox,
    QHBoxLayout
)

import logic

class GradesWindow(QMainWindow):
    """Main window for the Grades Application."""

    def __init__(self):
        """Initialize the window and connect its widgets."""
        super().__init__()

        uic.loadUi("GradeApp.ui", self)

        self.score_layout = self.ScoreLayout

        if self.score_layout is None:
            raise ValueError("Please add a vertical layout to ScoreContainer in Qt Designer.")

        self.score_inputs = []
        self.ResultsDisplay.setReadOnly(True)
        self.Attemptbox.valueChanged.connect(self.update_score_inputs)
        self.SubmitButton.clicked.connect(self.submit_student)
        self.update_score_inputs()

    def update_score_inputs(self):
        """Create the correct number of score boxes based on attempts."""

        while self.score_layout.count():
            item = self.score_layout.takeAt(0)

            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

        self.score_inputs.clear()

        attempts = self.Attemptbox.value()

        for number in range(attempts):

            row = QWidget()
            row_layout = QHBoxLayout(row)

            label = QLabel(f"Attempt {number + 1}:")

            score_box = QSpinBox()
            score_box.setObjectName(f"ScoreInput{number + 1}")
            score_box.setMinimum(0)
            score_box.setMaximum(100)

            row_layout.addWidget(label)
            row_layout.addWidget(score_box)

            self.score_layout.addWidget(row)

            self.score_inputs.append(score_box)


    def submit_student(self):
        """Validate the student information and calculate the grade."""

        name = self.NameInput.text().strip()

        if not logic.validate_name(name):
            self.MessageLabel.setText("Please enter a student name.")
            return

        scores = []

        for score_box in self.score_inputs:
            scores.append(score_box.value())

        if not logic.validate_scores(scores):
            self.MessageLabel.setText("Please enter valid scores.")
            return

        final_score = logic.calculate_final(scores)

        letter_grade = logic.grade(final_score)

        logic.record_student(name, scores, letter_grade)

        self.MessageLabel.setText("Student grades submitted successfully!")

        result = (
            f"Student: {name}\n"
            f"Attempt Scores: {scores}\n"
            f"Final Score: {final_score}\n"
            f"Letter Grade: {letter_grade}\n"
        )

        "online web/chatgpt/class documents helped throughout the gui when I couldn't quite get it to connect"
        "with the GradeApp"
        self.ResultsDisplay.append(result)

        self.NameInput.clear()

        for score_box in self.score_inputs:
            score_box.setValue(0)

        self.NameInput.clear()

        self.Attemptbox.setValue(1)

        for score_box in self.score_inputs:
            score_box.setValue(0)

        self.MessageLabel.clear()