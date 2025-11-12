from qgis.PyQt.QtWidgets import QAction
from qgis.PyQt.QtCore import Qt, QSize
from qgis.PyQt.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QToolBar, QTableWidget, QTableWidgetItem,
    QPushButton, QSizePolicy
)
from typing import List, Optional

class QuickTrainingWidget(QWidget):

    def __init__(self, parent=None, toolbar_actions: Optional[List[QAction]] = None):

        super().__init__(parent)

        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(main_layout)

        # Toolbar
        self.toolbar = QToolBar("QuickTraining Tools", self)
        self.toolbar.setIconSize(QSize(16, 16))  # typical QGIS icon size
        self.toolbar.setToolButtonStyle(Qt.ToolButtonIconOnly)
        main_layout.addWidget(self.toolbar)

        # Toolbar actions
        if toolbar_actions is None:
            toolbar_actions = []
        self.toolbar_actions = toolbar_actions
        for action in toolbar_actions:
            self.toolbar.addAction(action)

        # Table
        self.table = QTableWidget(self)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Column A", "Column B", "Column C"])
        self.table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(self.table.DoubleClicked | self.table.SelectedClicked)
        main_layout.addWidget(self.table)

        # Fill table with example data
        self.table.setRowCount(5)
        for r in range(5):
            for c in range(3):
                self.table.setItem(r, c, QTableWidgetItem(f"Item {r+1},{c+1}"))

        # Bottom buttons
        button_layout = QHBoxLayout()
        button_layout.setAlignment(Qt.AlignRight)

        self.btn_prev = QPushButton("Previous")
        self.btn_next = QPushButton("Next")

        button_layout.addWidget(self.btn_prev)
        button_layout.addWidget(self.btn_next)

        main_layout.addLayout(button_layout)


    def clean_up(self):

        ...





