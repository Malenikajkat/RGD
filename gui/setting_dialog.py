from PyQt6.QtWidgets import QDialog, QCheckBox, QComboBox, QVBoxLayout

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super(SettingsDialog, self).__init__(parent)
        layout = QVBoxLayout()
        
        check_box_theme = QCheckBox("Темная тема")
        combo_language = QComboBox()
        combo_language.addItems(['Русский', 'Английский'])
        
        layout.addWidget(check_box_theme)
        layout.addWidget(combo_language)
        
        self.setLayout(layout)