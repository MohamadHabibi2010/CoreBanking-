from ttkbootstrap import Frame,Combobox

class ChangeTheme(Frame):
    def __init__(self,parent):
        super().__init__(parent)

        self.main_window = parent

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.themes = ["Light","Dark"]

        self.combo = Combobox(self,values=self.themes,state="readonly",width=5)
        self.combo.grid(row=0,column=0,sticky="nsew")
        self.combo.current(1)

        self.combo.bind("<<ComboboxSelected>>",self.change_theme)


    def change_theme(self,e=None):
        current = self.combo.get()
        if current == self.themes[0]:
            self.main_window.style.theme_use("cosmo")
        if current == self.themes[1]:
            self.main_window.style.theme_use("cyborg")
