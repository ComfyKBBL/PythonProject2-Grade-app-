
"""Starts the Grades Application."""

import sys
from PyQt6.QtWidgets import QApplication
from gui import GradesWindow

def main():
    """Create and display the application window."""
    app = QApplication(sys.argv)

    window = GradesWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()

