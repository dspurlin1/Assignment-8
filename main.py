import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from asn8_ui import Ui_root


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_root()
        self.ui.setupUi(self)

        # Connect buttons to event handlers
        self.ui.btnS.clicked.connect(self.submit_handler)
        self.ui.btnR.clicked.connect(self.reset_handler)
        self.ui.btnQ.clicked.connect(self.quit_handler)

    def submit_handler(self):
        """Retrieve and validate form data, then display or print it."""
        first = self.ui.entFirst.text().strip()
        last = self.ui.entLast.text().strip()
        email = self.ui.entEmail.text().strip()
        phone = self.ui.entPhone.text().strip()

        # Validate required fields (marked with *)
        if not first or not last:
            QMessageBox.warning(
                self,
                "Validation Error",
                "First Name and Last Name are required fields."
            )
            return

        # Print data to console
        print("--- Form Submitted ---")
        print(f"First Name : {first}")
        print(f"Last Name  : {last}")
        print(f"Email      : {email}")
        print(f"Phone      : {phone}")
        print("----------------------")

        # Show confirmation message box
        QMessageBox.information(
            self,
            "Submitted",
            f"Name: {first} {last}\nEmail: {email}\nPhone: {phone}"
        )

    def reset_handler(self):
        """Clear all input fields."""
        self.ui.entFirst.clear()
        self.ui.entLast.clear()
        self.ui.entEmail.clear()
        self.ui.entPhone.clear()

    def quit_handler(self):
        """Close the application."""
        self.close()


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
