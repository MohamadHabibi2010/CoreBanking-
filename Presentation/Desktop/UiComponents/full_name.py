from ttkbootstrap import Frame , Entry

class FullName(Frame):
    def __init__(self,parent):
        super().__init__(parent)

        self.columnconfigure((0,1),weight=1)

        self.f_name_holder = "first name"
        self.l_name_holder = " last name"

        self.f_name = Entry(self,bootstyle="primary",width=15,foreground="gray")
        self.f_name.grid(row=0,column=0,padx=(0,5),sticky="ew")
        self.f_name.insert(0, self.f_name_holder)

        self.l_name = Entry(self,bootstyle="primary",width=15,foreground="gray")
        self.l_name.grid(row=0,column=1,sticky="ew")
        self.l_name.insert(0, self.l_name_holder)


        self.f_name.bind("<FocusIn>",lambda e: self.f_entry_focus(e))
        self.f_name.bind("<FocusOut>",lambda e: self.f_entry_focusout(e))

        self.l_name.bind("<FocusIn>",lambda e: self.l_entry_focus(e))
        self.l_name.bind("<FocusOut>",lambda e: self.l_entry_focusout(e))

    def f_entry_focus(self,event):
        if self.f_name.get() == self.f_name_holder:
            self.f_name.delete(0,"end")
            self.f_name.config(foreground="")

    def f_entry_focusout(self,event):
        if self.f_name.get() == "":
            self.f_name.insert(0,self.f_name_holder)
            self.f_name.config(foreground="gray")

    def l_entry_focus(self,event):
        if self.l_name.get() == self.l_name_holder:
            self.l_name.delete(0,"end")
            self.l_name.config(foreground="")

    def l_entry_focusout(self,event):
        if self.l_name.get() == "":
            self.l_name.insert(0,self.l_name_holder)
            self.l_name.config(foreground="gray")

    def get_f_name(self):
        value = self.f_name.get()
        if value == self.f_name_holder:
            return " "
        return value

    def get_l_name(self):
        value = self.l_name.get()
        if value == self.l_name_holder:
            return " "
        return value

