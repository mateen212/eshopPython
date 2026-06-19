from PySide6.QtWidgets import QWidget, QVBoxLayout, QCheckBox, QPushButton
class SettingsView(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QCheckBox("Enable Notifications"))
        layout.addWidget(QPushButton("Save Settings"))
        self.setLayout(layout)
