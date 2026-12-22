from ttkbootstrap import Frame,Label,Separator,Button


class SideBar(Frame):
    def __init__(self,master,vm):
        super().__init__(master)
        self.view_manager = vm


        self.VIEW = {
            2 :[("My Profile", "ProfileFrame"),
                ("Account Management","AccountManagementFrame"),
                 ("Employee Management","EmployeeManagementFrame"),
                 ("Create New Employee","RegisterFrame"),
                ("Dashboard","DashboardFrame")],

            1:[("My Profile","ProfileFrame"),
               ("Account Management","AccountManagementFrame"),
               ("Dashboard","DashboardFrame")]
        }


    def load_frames(self,role):
        for w in self.winfo_children():
            w.destroy()

        Label(self,text="Core Banking",
              font=("Segoe UI", 18, "bold")).grid(row=0,column=0,pady=10)

        Separator(self,orient="horizontal").grid(row=1,column=0,pady=10,sticky="ew")

        row = 2
        for text,view_name in self.VIEW[role]:
            Button(self,text=text,width=22,bootstyle="primary-outline",
                   command=lambda v =view_name : self.view_manager.show_frame(v)).grid(row=row,
                                                                                       column=0,
                                                                                       padx=10,
                                                                                       pady=10,
                                                                                       sticky="ew")
            row += 1


        Separator(self,orient="horizontal").grid(row=101,column=0,pady=10,sticky="ew")

        Button(self,text="Logout",bootstyle="danger-outline",
               width=22,command=self.logout).grid(row=102,column=0,pady=10,sticky="ew")


    def logout(self):
        self.view_manager.parent.show_frame("LoginFrame")
        self.destroy()