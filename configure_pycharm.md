# 1. Set QGIS interpreter
The Python interpreter that's under the `/apps/PythonX/` directory in the QGIS installation
```
C:/Program Files/QGIS 3.34.10/apps/Python312/python.exe
```
# 2. Recreate environment set by Python batch file 
There is a batch file in the QGIS folder that sets Python variables. The idea is to recreate this within PycCharm
```
C:\Program Files\QGIS 3.34.10\bin\python-qgis-ltr.bat
```

## 2.1. Add extra paths
**NOTE: Check if this is strictly necessary**
Under the _Python Interpeters_ menu, select _Show Interpreter Paths_  and add this:
```
C:\Program Files\QGIS 3.34.10\apps\qgis-ltr\python
```

## 2.2 Add environment variables
Under _Build, Execution, Deployment > Console > Python Console_, set these environment variables
```
QGIS_PREFIX_PATH=C:\Program Files\QGIS 3.34\apps\qgis-ltr
GDAL_FILENAME_IS_UTF8=YES
VSI_CACHE=TRUE
VSI_CACHE_SIZE=1000000
QT_PLUGIN_PATH=C:\Program Files\QGIS 3.34\apps\qgis-ltr\qtplugins;C:\Program Files\QGIS 3.34\apps\qt5\plugins
PYTHONPATH=C:\Program Files\QGIS 3.34.10\apps\qgis-ltr\python
```

# 3. Install qgis-stubs
Install [qgis-stubs](https://pypi.org/project/qgis-stubs/) through `pip` or through the IDE