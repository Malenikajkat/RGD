STYLE = """
QWidget {
    font-family: Arial;
}

QPushButton {
    background-color: #4CAF50;
    color: white;
    border-radius: 5px;
    padding: 5px 10px;
    min-width: 100px;
    min-height: 30px;
}

QPushButton:pressed {
    background-color: #45a049;
}

QLabel {
    color: black;
    min-width: 100px;
    min-height: 30px;
    padding: 5px;
}

QLineEdit {
    background-color: white;
    border: 1px solid gray;
    border-radius: 5px;
    padding: 5px;
    min-width: 200px;
    min-height: 30px;
}

QComboBox {
    background-color: white;
    border: 1px solid gray;
    border-radius: 5px;
    padding: 5px;
    min-width: 200px;
    min-height: 30px;
}

QCheckBox {
    spacing: 5px;
    min-width: 100px;
    min-height: 30px;
}

QCheckBox::indicator {
    width: 13px;
    height: 13px;
}

QCheckBox::indicator:unchecked {
    image: url(./icons/unchecked.png);
}

QCheckBox::indicator:checked {
    image: url(./icons/checked.png);
}

QGroupBox {
    margin-top: 10px;
    padding: 10px;
    border: 1px solid gray;
    border-radius: 5px;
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

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    background: none;
}

QScrollBar::up-arrow:vertical,
QScrollBar::down-arrow:vertical {
    background: none;
}

QScrollBar::add-page:vertical,
QScrollBar::sub-page:vertical {
    background: none;
}

QRadioButton {
    min-width: 100px;
    min-height: 30px;
}

QDateTimeEdit {
    min-width: 200px;
    min-height: 30px;
}

QComboBox QAbstractItemView {
    min-width: 200px;
    min-height: 30px;
}

QScrollArea {
    border: 1px solid gray;
    border-radius: 5px;
}

QScrollArea QWidget {
    padding: 10px;
}

QScrollArea QScrollBar:vertical {
    width: 15px;
}

QScrollArea QScrollBar:horizontal {
    height: 15px;
}

QScrollArea QScrollBar::handle:vertical {
    background-color: #888888;
    min-height: 20px;
}

QScrollArea QScrollBar::handle:horizontal {
    background-color: #888888;
    min-width: 20px;
}

QScrollArea QScrollBar::add-line:vertical,
QScrollArea QScrollBar::sub-line:vertical {
    background: none;
}

QScrollArea QScrollBar::up-arrow:vertical,
QScrollArea QScrollBar::down-arrow:vertical {
    background: none;
}

QScrollArea QScrollBar::add-page:vertical,
QScrollArea QScrollBar::sub-page:vertical {
    background: none;
}

QScrollArea QScrollBar::add-line:horizontal,
QScrollArea QScrollBar::sub-line:horizontal {
    background: none;
}

QScrollArea QScrollBar::left-arrow:horizontal,
QScrollArea QScrollBar::right-arrow:horizontal {
    background: none;
}

QScrollArea QScrollBar::add-page:horizontal,
QScrollArea QScrollBar::sub-page:horizontal {
    background: none;
}

#icon-buttons-container {
    position: absolute;
    right: 10px;
    top: 10px;
}

.icon-button {
    background-color: transparent;
    border: none;
    padding: 5px;
    margin: 5px;
}

.icon-button:hover {
    background-color: rgba(0, 0, 0, 0.1); /* полупрозрачный фон при наведении */
}

.icon-button:focus {
    outline: none;
}

.icon-button img {
    max-width: 100px;
    max-height: 100px;
}


QMessageBox {
    min-width: 150px;
    min-height: 600px;
}
"""

def apply_styles(app):
    app.setStyle("Fusion")  
    app.setPalette(app.style().standardPalette())  
    app.setStyleSheet(STYLE)  