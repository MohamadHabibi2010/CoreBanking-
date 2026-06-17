from ttkbootstrap import  Frame
from Presentation.Desktop.Frames.Register.part_1 import Part1
from Presentation.Desktop.Frames.Register.part_2 import Part2




class Register(Frame):
    def __init__(self,parent,logic,manager):
        super().__init__(parent)

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        self.pages = {}

        self.manager = manager

        self.pages={
            "p1" : Part1(self,manager,logic),
            "p2" : Part2(self,manager,logic),
        }
        for f in self.pages.values():
            f.grid(row=0,column=0,sticky="nsew")

        self.show("p1")


    def show(self,name):
        frame = self.pages[name]

        frame.grid(row=0,column=0,sticky="nsew")

        frame.tkraise()

        width,height = frame.size
        self.manager.application_window.resize(width,height)
