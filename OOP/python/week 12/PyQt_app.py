# -*- coding: utf-8 -*-
"""
Created on Sun Dec  1 16:13:22 2024

@author: Asus
"""

from PyQt5.QtWidgets import *
from PyQt5.QtGui import QFont

def main():
    app = QApplication([])
    window = QWidget()
    window.setGeometry(100, 100, 200, 300)
    window.setWindowTitle("My Simple Graphical User Interface")
    
    layout = QVBoxLayout()
    
    label = QLabel("Press the Button Below")
    textbox = QTextEdit()
    button = QPushButton("Press ME!")
    button.clicked.connect(lambda: on_clicked(textbox.toPlainText()))
    
    layout.addWidget(label)
    layout.addWidget(textbox)
    layout.addWidget(button)
    
    window.setLayout(layout)
    
    # label = QLabel(window)
    # label.setText("Press the Button Below")
    # label.setFont(QFont("Arial", 16))
    # label.move(50, 100)
    
    window.show()
    app.exec_()
    
def on_clicked(msg):
    message = QMessageBox()
    message.setText(msg)
    message.exec_()
    
if __name__ == '__main__':
    main()
    