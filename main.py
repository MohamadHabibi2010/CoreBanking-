from Presentation.viewmanager import ViewManager
from Presentation.window import MainWindow
from Container.container import Container

window = MainWindow("CoreBanking")
container = Container()
manager = ViewManager(window, container)
manager.show_frame("LoginFrame")
window.show()
