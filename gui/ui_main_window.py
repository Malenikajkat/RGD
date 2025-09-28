# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PyQt6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PyQt6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PyQt6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QMainWindow,
    QSizePolicy, QSplitter, QTableWidget, QTableWidgetItem,
    QToolBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.btn_orders = QAction(MainWindow)
        self.btn_orders.setObjectName(u"btn_orders")
        self.btn_schedule = QAction(MainWindow)
        self.btn_schedule.setObjectName(u"btn_schedule")
        self.btn_help = QAction(MainWindow)
        self.btn_help.setObjectName(u"btn_help")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.splitter = QSplitter(self.centralwidget)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Orientation.Vertical)
        self.tbl_orders = QTableWidget(self.splitter)
        if (self.tbl_orders.columnCount() < 1):
            self.tbl_orders.setColumnCount(1)
        if (self.tbl_orders.rowCount() < 1):
            self.tbl_orders.setRowCount(1)
        self.tbl_orders.setObjectName(u"tbl_orders")
        self.splitter.addWidget(self.tbl_orders)
        self.tbl_schedule = QTableWidget(self.splitter)
        if (self.tbl_schedule.columnCount() < 1):
            self.tbl_schedule.setColumnCount(1)
        if (self.tbl_schedule.rowCount() < 1):
            self.tbl_schedule.setRowCount(1)
        self.tbl_schedule.setObjectName(u"tbl_schedule")
        self.splitter.addWidget(self.tbl_schedule)

        self.horizontalLayout.addWidget(self.splitter)

        MainWindow.setCentralWidget(self.centralwidget)
        self.toolBar = QToolBar(MainWindow)
        self.toolBar.setObjectName(u"toolBar")
        MainWindow.addToolBar(self.toolBar)

        self.toolBar.addAction(self.btn_orders)
        self.toolBar.addAction(self.btn_schedule)
        self.toolBar.addAction(self.btn_help)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)


    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0421\u0438\u0441\u0442\u0435\u043c\u0430 \u0431\u0440\u043e\u043d\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u044f \u0431\u0438\u043b\u0435\u0442\u043e\u0432", None))
        self.btn_orders.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043a\u0430\u0437\u044b", None))
        self.btn_schedule.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.btn_help.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0440\u0430\u0432\u043a\u0430", None))
