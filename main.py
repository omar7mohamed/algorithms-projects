from PyQt5.QtWidgets import QApplication
from gui import HuffmanApp
import sys

def main():
    app = QApplication(sys.argv)
    window = HuffmanApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()