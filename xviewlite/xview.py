import sys
from PyQt5 import  QtWidgets, uic

from xas.xasproject import XASProject

from xviewlite.resources import package_file
from xviewlite.widgets import widget_xview_data, widget_xview_project, widget_xview_xfit

if sys.platform == 'darwin':
    ui_path = package_file('ui', 'ui_xview-mac.ui')
    print('mac')
else:
    ui_path = package_file('ui', 'ui_xview.ui')

class XviewGui(*uic.loadUiType(ui_path)):
    def __init__(self,
                 *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.setupUi(self)
        self.project = XASProject()

        self.widget_data = widget_xview_data.UIXviewData( parent=self)
        self.layout_data.addWidget(self.widget_data)

        self.widget_project = widget_xview_project.UIXviewProject(parent=self)
        self.layout_project.addWidget(self.widget_project)

        self.widget_xfit = widget_xview_xfit.UIXFIT(parent=self)
        self.layout_xfit.addWidget(self.widget_xfit)

    def set_figure(self, axis, canvas, label_x='', label_y=''):
        axis.legend(fontsize='small')
        axis.grid(alpha=0.4)
        axis.set_ylabel(label_y, size='13')
        axis.set_xlabel(label_x, size='13')
        canvas.draw_idle()

def main(argv=None):
    """Start the application and return its exit status."""
    app = QtWidgets.QApplication(sys.argv if argv is None else argv)
    window = XviewGui()
    window.show()
    return app.exec_()


if __name__ == '__main__':
    sys.exit(main())
