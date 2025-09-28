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
        self.horizontalLayout.setContentsMargins(-1, -1, -1, 0)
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
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Система бронирования билетов", None))
        self.btn_orders.setText(QCoreApplication.translate("MainWindow", u"Заказы", None))
        self.btn_schedule.setText(QCoreApplication.translate("MainWindow", u"Расписание", None))
        self.btn_help.setText(QCoreApplication.translate("MainWindow", u"Справка", None))