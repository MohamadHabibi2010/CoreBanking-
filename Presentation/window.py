from ttkbootstrap import Window
from Presentation.Desktop.Share.change_theme import ChangeTheme

class MainWindow(Window):
    def __init__(self,app_title):
        super().__init__(themename = "cyborg")
        self.title(app_title)

        self.columnconfigure((0,1), weight=1)
        self.rowconfigure(1, weight=1)
        self.columnconfigure(1, weight=2)

        self.theme_box = ChangeTheme(self)
        self.theme_box.grid(row=0, column=2, pady=10,padx=10,sticky="e")


    def resize(self,width,height):
        self.geometry(f"{width}x{height}")

    def show(self):
        self.mainloop()
