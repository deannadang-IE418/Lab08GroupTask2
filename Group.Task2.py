import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QIntValidator
from PySide6.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel, QLineEdit,
    QVBoxLayout, QHBoxLayout
)

# --- Optional pandas storage (falls back to a list) ---
try:
    import pandas as pd
    USE_PANDAS = True
    df = pd.DataFrame(columns=["name", "age"])
except Exception:
    USE_PANDAS = False
    df = []  # list of {"name": ..., "age": ...}

def print_latest():
    print("Saved row. Latest rows:")
    if USE_PANDAS:
        print(df.tail(5))
    else:
        for row in df[-5:]:
            print(row)

# --- UI ---
app = QApplication(sys.argv)
win = QWidget()
win.setWindowTitle("Student Form")

title = QLabel("Enter student info:")
title.setAlignment(Qt.AlignLeft)

name_label = QLabel("Name")
name_input = QLineEdit(placeholderText="Enter your name")

age_label = QLabel("Age")
age_input = QLineEdit(placeholderText="Enter your age")
age_input.setValidator(QIntValidator(0, 150, age_input))

submit_btn = QPushButton("Submit")
clear_btn  = QPushButton("Clear")
feedback   = QLabel("")

# --- Handlers ---
def submit_form():
    name = name_input.text().strip()
    age_text = age_input.text().strip()
    age_val = int(age_text) if age_text.isdigit() else None

    if not name:
        msg = "Please enter a name"
        print(msg); feedback.setText(msg); return
    if age_val is None or age_val == 0:
        msg = "Please enter an age"
        print(msg); feedback.setText(msg); return

    print(f"Submitted -> Name: {name}, Age: {age_val}")

    if USE_PANDAS:
        df.loc[len(df)] = {"name": name, "age": age_val}
    else:
        df.append({"name": name, "age": age_val})

    print_latest()
    feedback.setText(f"Saved: {name} ({age_val})")

def clear_form():
    name_input.clear()
    age_input.clear()
    feedback.setText("")

# --- Wire up ---
submit_btn.clicked.connect(submit_form)
clear_btn.clicked.connect(clear_form)

# --- Layout ---
layout = QVBoxLayout()
layout.addWidget(title)

row1 = QHBoxLayout(); row1.addWidget(name_label); row1.addWidget(name_input)
row2 = QHBoxLayout(); row2.addWidget(age_label);  row2.addWidget(age_input)
btns = QHBoxLayout(); btns.addWidget(submit_btn); btns.addWidget(clear_btn)

layout.addLayout(row1)
layout.addLayout(row2)
layout.addLayout(btns)
layout.addWidget(feedback)

win.setLayout(layout)
win.show()
sys.exit(app.exec())
