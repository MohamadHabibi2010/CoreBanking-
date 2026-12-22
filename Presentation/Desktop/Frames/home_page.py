from ttkbootstrap import Frame
from Presentation.Desktop.Frames.side_bar import SideBar

class HomePage(Frame):
    def __init__(self,master,vm,current_user):
        super().__init__(master)
        self.employee = current_user
        self.view_manager = vm

        self.grid_columnconfigure(0,weight=0)
        self.grid_columnconfigure(1,weight=1)
        self.grid_rowconfigure(0,weight=1)

        self.context_frame = Frame(self,padding=25)
        self.context_frame.grid(row=0,column=1,pady=20,padx=20,sticky="nsew")
        self.context_frame.grid_columnconfigure(0,weight=1)
        self.context_frame.grid_rowconfigure(0,weight=1)

        self.context_manager = vm.create_child(self.context_frame)

        self.sidebar = SideBar(self,self.context_manager)
        self.sidebar.grid(row=0,column=0,sticky="ns")
        self.sidebar.load_frames(current_user.role.value)

        self.context_manager.show_frame("ProfileFrame")