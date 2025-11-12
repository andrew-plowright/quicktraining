from qgis.utils import plugins
from qgis.core import QgsApplication, Qgis, QgsMessageLog
from qgis.gui import QgisInterface, QgsDockWidget

from qgis.PyQt.QtGui import QAction, QIcon
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtWidgets import QToolBar

from quicktraining.__about__ import __title__
from quicktraining.gui.quick_training_widget import QuickTrainingWidget

from ThRasE.thrase import ThRasE


class QuickTrainingPlugin:

    def __init__(self, iface: QgisInterface):
        self.dock_widget = None
        self.iface = iface
        self.actions = []
        self.thrase = None
        self.toolbar = None

        QgsMessageLog.logMessage("Hello from my plugin!!!", __title__, Qgis.Info)

    # ----------------
    # Internal methods
    # ----------------

    def _get_thrace(self) -> ThRasE:
        """
        Get the ThRasE plugin
        """
        if self.thrase:
            return self.thrase
        else:
            plugin = plugins.get("ThRasE")
            if plugin:
                self.thrase = plugin
                return self.thrase
            else:
                self.iface.messageBar().pushMessage(
                    "Plugin Error",
                    "ThRasE plugin is not loaded",
                    level=Qgis.Critical,  # or Qgis.Warning, Qgis.Info
                    duration=5  # seconds, optional
                )

    def _add_action(self, action):

        # Add to our custom toolbar
        if self.toolbar:
            self.toolbar.addAction(action)

        # Add to plugin menu
        self.iface.addPluginToMenu(__title__, action)

        # Add to list (this will facilitate clean-up later
        self.actions.append(action)

    def _icon(self, icon_name) -> QIcon:

        return QgsApplication.getThemeIcon(f"{icon_name}.svg")

    # ----------------
    # Core methods
    # ----------------

    def initGui(self):

        # Toolbar
        self.toolbar = QToolBar(__title__, self.iface.mainWindow())
        self.iface.addToolBar(self.toolbar)

        # Action: load sample set
        self.action_sample_set = QAction(self._icon("mActionFileOpen"), "Load sample set", self.iface.mainWindow())
        self.action_sample_set.setStatusTip("Load sample set")
        self.action_sample_set.triggered.connect(self.load_sample_set)
        self._add_action(self.action_sample_set)

        # Action: previous sample
        self.action_previous_sample = QAction(self._icon("mActionArrowLeft"), "Previous sample",
                                              self.iface.mainWindow())
        self.action_previous_sample.setStatusTip("Previous sample")
        self.action_previous_sample.triggered.connect(self.previous_sample)
        self._add_action(self.action_previous_sample)

        # Action: next sample
        self.action_next_sample = QAction(self._icon("mActionArrowRight"), "Next sample", self.iface.mainWindow())
        self.action_next_sample.setStatusTip("Next sample")
        self.action_next_sample.triggered.connect(self.next_sample)
        self._add_action(self.action_next_sample)

        # Load Dock Widget
        self.dock_widget = QgsDockWidget(__title__, self.iface.mainWindow())
        self.dock_widget.setWidget(QuickTrainingWidget(self.dock_widget, toolbar_actions=self.actions))
        self.iface.addDockWidget(Qt.RightDockWidgetArea, self.dock_widget)

    def unload(self):
        for action in self.actions:
            # Remove action from plugin menu
            self.iface.removePluginMenu(__title__, action)
            action.deleteLater()
        self.actions.clear()

        # Remove toolbar
        if self.toolbar:
            self.toolbar.deleteLater()
            self.toolbar = None

        # Clean up dock widget and remove
        if self.dock_widget:

            # Clean up method within custom widget
            self.dock_widget.widget().clean_up()

            self.dock_widget.hide()
            self.iface.removeDockWidget(self.dock_widget)
            self.dock_widget.deleteLater()
            self.dock_widget = None

    # ----------------
    # Action methods
    # ----------------

    def test_action(self):
        print("test succeeded")

    def previous_sample(self):
        ...

    def next_sample(self):
        ...

    def load_sample_set(self):
        thrase = self._get_thrace()
        thrase.run()
        QgsMessageLog.logMessage("It looks like thrase didn't freeze. NICE!", __title__, Qgis.Info)