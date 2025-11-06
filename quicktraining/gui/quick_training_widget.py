# Project


# Standard
from pathlib import Path
import os

# qgis
from qgis.core import QgsMessageLog, QgsProject, Qgis, QgsApplication, QgsSettings, QgsMapLayer

# PyQt
from qgis.PyQt import uic
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtWidgets import QWidget, QHeaderView, QFileDialog, QPushButton, QToolBar, QAction
from qgis.PyQt.QtXml import QDomDocument, QDomElement

class QuickTrainingWidget(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)



        # Load UI file
        uic.loadUi(Path(__file__) / "gui/{}.ui".format(Path(__file__).stem), self)



        # Toolbar
        self.toolbar = QToolBar()
        self.toolbar_layout.addWidget(self.toolbar)
        self.toolbar.addAction(self.action_add_template)
        self.toolbar.addAction(self.action_clear_templates)
        self.toolbar.addAction(self.action_load_templates)
        self.toolbar.addAction(self.action_save_templates)
        self.toolbar.setIconSize(QSize(18,18))





    def clean_up(self):

        ...





