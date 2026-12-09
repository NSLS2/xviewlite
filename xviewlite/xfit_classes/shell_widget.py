from PyQt5 import uic

from xviewlite.resources import package_file


class Shell(*uic.loadUiType(package_file('ui', 'ui_shell.ui'))):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


# if __name__ == '__main__':
#     app = QtWidgets.QApplication([])
#     window = Shell()
#     window.show()
#     exit(app.exec_())