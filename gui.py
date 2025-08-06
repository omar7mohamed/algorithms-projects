import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from huffman import HuffmanCoding
from visualizer import draw_huffman_tree


class HuffmanApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Huffman Coding Tool")
        self.setMinimumSize(1000, 700)
        self.huffman = HuffmanCoding()
        self.init_ui()

    def init_ui(self):
        self.setup_central_widget()
        self.setup_menu()
        self.setup_status_bar()

    def setup_central_widget(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        tabs = QTabWidget()
        layout.addWidget(tabs)

        self.setup_encoder_tab(tabs)
        self.setup_codes_tab(tabs)
        self.setup_freq_tab(tabs)

    def setup_encoder_tab(self, tabs):
        tab = QWidget()
        layout = QVBoxLayout(tab)

        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Enter text to encode...")

        btn_layout = QHBoxLayout()
        self.encode_btn = QPushButton("Encode", clicked=self.encode_text)
        self.decode_btn = QPushButton("Decode", clicked=self.decode_text)
        self.tree_btn = QPushButton("Show Tree", clicked=self.visualize_tree)
        self.reset_btn = QPushButton("Reset", clicked=self.reset_all)

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)

        stats = QHBoxLayout()
        self.orig_size = QLabel("Original: 0 bytes")
        self.comp_size = QLabel("Compressed: 0 bytes")
        self.ratio = QLabel("Ratio: 0%")

        btn_layout.addWidget(self.encode_btn)
        btn_layout.addWidget(self.decode_btn)
        btn_layout.addWidget(self.tree_btn)
        btn_layout.addWidget(self.reset_btn)

        stats.addWidget(self.orig_size)
        stats.addWidget(self.comp_size)
        stats.addWidget(self.ratio)

        layout.addWidget(QLabel("Input Text:"))
        layout.addWidget(self.input_text)
        layout.addLayout(btn_layout)
        layout.addWidget(QLabel("Encoded Output:"))
        layout.addWidget(self.output_text)
        layout.addLayout(stats)

        tabs.addTab(tab, "Encoder")

    def setup_codes_tab(self, tabs):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        self.code_table = QTextEdit()
        self.code_table.setReadOnly(True)
        self.code_table.setFont(QFont("Courier New", 10))
        layout.addWidget(self.code_table)
        tabs.addTab(tab, "Huffman Codes")

    def setup_freq_tab(self, tabs):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        self.freq_table = QTextEdit()
        self.freq_table.setReadOnly(True)
        self.freq_table.setFont(QFont("Courier New", 10))
        layout.addWidget(self.freq_table)
        tabs.addTab(tab, "Frequencies")

    def encode_text(self):
        text = self.input_text.toPlainText()
        if not text:
            QMessageBox.warning(self, "Error", "Input text is empty!")
            return

        try:
            encoded, tree = self.huffman.encode(text)
            self.output_text.setPlainText(encoded)
            self.update_stats(text, encoded)
            self.update_code_table()
            self.update_freq_table()
            self.statusBar().showMessage("Encoding successful", 3000)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Encoding failed: {str(e)}")

    def decode_text(self):
        encoded = self.output_text.toPlainText()
        if not encoded:
            QMessageBox.warning(self, "Error", "No encoded text available")
            return

        try:
            decoded = self.huffman.decode(encoded)
            self.input_text.setPlainText(decoded)
            self.statusBar().showMessage("Decoding successful", 3000)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Decoding failed: {str(e)}")

    def visualize_tree(self):
        if not hasattr(self.huffman, 'tree_root') or not self.huffman.tree_root:
            QMessageBox.warning(self, "Error", "Encode text first to generate tree")
            return
        draw_huffman_tree(self.huffman.tree_root)

    def update_stats(self, text, encoded):
        orig = len(text.encode('utf-8'))
        comp = (len(encoded) + 7) // 8
        ratio = (comp / orig) * 100 if orig > 0 else 0

        self.orig_size.setText(f"Original: {orig} bytes")
        self.comp_size.setText(f"Compressed: {comp} bytes")
        self.ratio.setText(f"Ratio: {ratio:.2f}%")

    def update_code_table(self):
        if not hasattr(self.huffman, 'codes'):
            return

        codes = sorted(self.huffman.codes.items(), key=lambda x: (len(x[1]), x[1]))
        table = "Char | Code\n-----|-----\n"
        table += '\n'.join(f"{repr(c)[1:-1] if c in '\\n\\t ' else c:^4} | {code}"
                           for c, code in codes)
        self.code_table.setPlainText(table)

    def update_freq_table(self):
        if not hasattr(self.huffman, 'frequencies'):
            return

        freqs = sorted(self.huffman.frequencies.items(), key=lambda x: -x[1])
        table = "Char | Freq\n-----|-----\n"
        table += '\n'.join(f"{repr(c)[1:-1] if c in '\\n\\t ' else c:^4} | {f}"
                           for c, f in freqs)
        self.freq_table.setPlainText(table)

    def reset_all(self):
        self.huffman = HuffmanCoding()
        self.input_text.clear()
        self.output_text.clear()
        self.code_table.clear()
        self.freq_table.clear()
        self.orig_size.setText("Original: 0 bytes")
        self.comp_size.setText("Compressed: 0 bytes")
        self.ratio.setText("Ratio: 0%")
        self.statusBar().showMessage("Reset complete", 3000)

    def setup_menu(self):
        menubar = self.menuBar()
        file_menu = menubar.addMenu("File")
        file_menu.addAction("Open", self.open_file)
        file_menu.addAction("Save", self.save_output)
        file_menu.addSeparator()
        file_menu.addAction("Exit", self.close)
        help_menu = menubar.addMenu("Help")
        help_menu.addAction("About", self.show_about)

    def setup_status_bar(self):
        self.statusBar().showMessage("Ready")

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open Text File", "", "Text Files (*.txt)")
        if path:
            with open(path, 'r') as f:
                self.input_text.setPlainText(f.read())

    def save_output(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save Output", "", "Text Files (*.txt)")
        if path:
            with open(path, 'w') as f:
                f.write(self.output_text.toPlainText())

    def show_about(self):
        QMessageBox.about(self, "About", "Huffman Coding Tool\nVersion 1.0")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    window = HuffmanApp()
    window.show()
    sys.exit(app.exec_())