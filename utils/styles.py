STYLE = """
QWidget {
    font-family: Times New Roman; /* Исправляем название шрифта */
}

QPushButton {
    background-color: #4CAF50;
    color: white;
    border-radius: 5px;
    padding: 5px 10px;
}

QPushButton:pressed {
    background-color: #45a049;
}

QLabel {
    color: black;
}

QLineEdit {
    background-color: white;
    border: 1px solid gray;
    border-radius: 5px;
    padding: 5px;
    height: 25px; /* Минимальная высота поля */
}

QComboBox {
    background-color: white;
    border: 1px solid gray;
    border-radius: 5px;
    padding: 5px;
}

QCheckBox {
    spacing: 5px;
}

QCheckBox::indicator {
    width: 13px;
    height: 13px;
    margin-left: 3px; /* Небольшой отступ слева */
}

QCheckBox::indicator:unchecked {
    image: url(:/icons/unchecked.png);
}

QCheckBox::indicator:checked {
    image: url(:/icons/checked.png);
}

QGroupBox {
    margin-top: 1ex;
}

QGroupBox::title {
    subcontrol-position: top center;
    padding-right: 10px;
    padding-left: 10px;
}

QTabBar::tab {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 lightgray, stop:1 darkgray);
    min-width: 8ex;
    padding: 5px;
}

QTabBar::tab:selected {
    background-color: #fafafa;
}

QScrollBar:vertical {
    background-color: #f0f0f0;
    width: 12px;
    margin: 0px 0px 0px 0px;
}

QScrollBar::handle:vertical {
    background-color: #888888;
    min-height: 20px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    background: none;
}

QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical {
    background: none;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}
"""

def apply_styles(app):
    app.setStyle("Fusion")
    app.setPalette(app.style().standardPalette())
    app.setStyleSheet(STYLE)