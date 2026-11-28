#!/usr/bin/python3

import sys
import time
from random import randint
from PyQt5.QtCore import QObject, QUrl, Qt, pyqtSignal, QTimer
from PyQt5.QtWidgets import QApplication
from PyQt5.QtQml import QQmlApplicationEngine, qmlRegisterType, QQmlEngine, QQmlComponent
from PyQt5 import QtCore, QtGui
from PyQt5.QtQuick import QQuickView

def change():
	gauge.setProperty('gaugevalue', randint(0, 10000))
		
	
		
def move():
	change(gauge, x)
	


if __name__ == "__main__":
	app = QApplication(sys.argv)
	view = QQuickView()
	view.setSource(QUrl('full_gauge.qml'))
	gauge = view.findChild(QObject, 'test_gauge')
	print("THISONE", gauge.property('gaugevalue'))
	
	gauge.setProperty('gauge_value', 10000)

	view.show()
	x = -1
	timer = QTimer()
	timer.timeout.connect(change)
	timer.start(500)
	
	
	# for i in range(10000):
	# 	gauge.setProperty('gaugevalue', i)
	# 	time.sleep(0.00005)
	# for i in range(10000, 0, -1):
	# 	gauge.setProperty('gaugevalue', i)
	# 	time.sleep(0.00005)
	sys.exit(app.exec_())