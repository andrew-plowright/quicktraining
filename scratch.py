# sys.path.apend("/home/andrew/.local/share/QGIS/QGIS3/profiles/default/python/plugins")
from ThRasE import thrase

# Initialize plugin
plugin = thrase.ThRasE(iface)
plugin.initGui()
plugin.run()

# Get layer to edit
target_layer = QgsProject.instance().mapLayersByName("test_target")[0]
ref_layer = QgsProject.instance().mapLayersByName("00049_raw_inputs")[0]

# Get dialog
dlg = thrase.ThRasE.dialog

# Note that this seems to have access to the InitDialog window
dlg.init_dialog


# Get layer editing selection combo box
edit_combobox = dlg.QCBox_LayerToEdit
edit_combobox.setLayer(target_layer)
dlg.select_layer_to_edit(target_layer)

# Access the view widget
view_widget = dlg.view_widgets[0]

# First view layer (target)
lyr_toolbar1 = view_widget.layer_toolbar_widget_1
lyr_toolbar1_combobox = lyr_toolbar1.QCBox_RenderFile
lyr_toolbar1_combobox.setLayer(target_layer)
lyr_toolbar1.set_render_layer(lyr_toolbar1_combobox.currentLayer())
lyr_toolbar1.layerOpacity.setValue(30)

# Second view layer (reference)
lyr_toolbar2 =view_widget.layer_toolbar_widget_2
lyr_toolbar2_combobox = lyr_toolbar2.QCBox_RenderFile
lyr_toolbar2_combobox.setLayer(ref_layer)
lyr_toolbar2.set_render_layer(lyr_toolbar2_combobox.currentLayer())

# Set recode values
# Rows: starts at 0
# Cols: 2 - Curr Value
#       3 - New Value
recode_table = dlg.recodePixelTable
recode_table.item(1,3).setText('5')