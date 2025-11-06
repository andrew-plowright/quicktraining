

from qgis.utils import plugins
from qgis.PyQt.QtGui import QAction, QIcon
from qgis.core import QgsApplication, Qgis, QgsMessageLog

from quicktraining.__about__ import __title__
from quicktraining.gui.quick_training_widget import QuickTrainingWidget
from qgis.gui import QgisInterface
from ThRasE.thrase import ThRasE

class QuickTrainingPlugin:

    def __init__(self, iface: QgisInterface):
        self.dock_widget = None
        self.iface = iface
        self.actions = []
        self.thrase = None

        # Action: load sample set
        self.action_sample_set = QAction(self._icon("mActionFileOpen"), "Load sample set", self.iface.mainWindow())
        self.action_sample_set.setStatusTip("Load sample set")
        self.action_sample_set.triggered.connect(self.load_sample_set)
        self._add_action(self.action_sample_set)

        # Action: previous sample
        self.action_previous_sample = QAction(self._icon("mActionArrowLeft"), "Previous sample", self.iface.mainWindow())
        self.action_previous_sample.setStatusTip("Previous sample")
        self.action_previous_sample.triggered.connect(self.previous_sample)
        self._add_action(self.action_previous_sample)

        # Action: next sample
        self.action_next_sample = QAction(self._icon("mActionArrowRight"), "Next sample", self.iface.mainWindow())
        self.action_next_sample.setStatusTip("Next sample")
        self.action_next_sample.triggered.connect(self.next_sample)
        self._add_action(self.action_next_sample)

        QgsMessageLog.logMessage("Hello from my plugin!!!", __title__, Qgis.Info)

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

    def _get_thrace(self) -> ThRasE:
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
        """Helper to add and track actions."""
        self.iface.addToolBarIcon(action)
        self.iface.addPluginToMenu(__title__, action)
        self.actions.append(action)

    def _icon(self, icon_name) -> QIcon:

        return QgsApplication.getThemeIcon(f"{icon_name}.svg")

    def initGui(self):
        ...

        # # Load Dock Widget
        # self.dock_widget = QDockWidget(__title__, self.iface.mainWindow())
        # self.dock_widget.setWidget(QuickTrainingWidget(self.iface.mainWindow()))
        # self.iface.addDockWidget(Qt.RightDockWidgetArea, self.dock_widget)


    def unload(self):
        for action in self.actions:
            self.iface.removeToolBarIcon(action)
            self.iface.removePluginMenu("__title__", action)
        # # Clean up templates
        # self.dock_widget.widget().clean_up()
        #
        # # Clean up dock widget
        # self.dock_widget.hide()
        # self.iface.removeDockWidget(self.dock_widget)
        # self.dock_widget.deleteLater()

