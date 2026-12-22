from ttkbootstrap import Frame,Button,Label,Combobox
from Presentation.Desktop.UiComponents.email import Email
from Presentation.Desktop.UiComponents.captcha import Captcha
from Presentation.Desktop.UiComponents.username import UserName
from Presentation.Desktop.UiComponents.full_name import FullName
from ttkbootstrap.dialogs import Messagebox
from Common.DTO.employee_dto import EmployeeDTO
from Common.CustomException.main_exception import ApplicationException

class RegisterFrame(Frame):
    def __init__(self,parent,vm,register_business):
        super().__init__(parent)
        self.parent = parent
        self.view_manager = vm
        self.register = parent
        self.register_business = register_business

        self.grid_columnconfigure(0,weight=1)
        self.grid_rowconfigure(1,weight=1)


        card =Frame(self)
        card.grid(row=1,column=0)
        card.grid_columnconfigure(0,weight=1)

        Label(card,text="Register",font=("Segoe UI", 18, "bold")).grid(row=0,column=0,pady=20,sticky="n")

        self.full_name = FullName(card)
        self.full_name.grid(row=1,column=0,pady=(40,20),sticky='we')

        self.username_entry = UserName(card)
        self.username_entry.grid(row=2, column=0,sticky="we",pady=(0,20))
        self.username_entry.entry_focusout(None)

        self.email_entry = Email(card)
        self.email_entry.grid(row=3, column=0,sticky="we",pady=(0,20))

        self.role_entry = Combobox(card,width=15,values=['1-Banker','2-Admin'],state="readonly")
        self.role_entry.grid(row=4,column=0,sticky="w",padx=(0,5),pady=(0,20))
        self.role_entry.current(0)

        self.gender_entry = Combobox(card,width=15,values=['Male','Female'],state="readonly")
        self.gender_entry.grid(row=4,column=0,sticky="e",padx=(5,0),pady=(0,20))
        self.gender_entry.current(0)

        self.captcha_entry = Captcha(card)
        self.captcha_entry.grid(row=5, column=0,sticky="we",pady=(0,20))

        self.register_button = Button(card, bootstyle="primary-outline", text="register",command = self.logic_response)
        self.register_button.grid(row=6, column=0, ipadx=30,sticky="e", pady=(0, 20))

        self.captcha_entry.refresh_captcha()


    def entry_sender(self):
        employee = EmployeeDTO(first_name=self.full_name.get_f_name(),
                               last_name=self.full_name.get_l_name(),
                               username=self.username_entry.get(),
                               email=self.email_entry.get(),
                               gender=self.gender_entry.get()[0],
                               role_id=int(self.role_entry.get().split('-')[0]),
                               password=None)
        return self.register_business.validate_register_values(employee,
                                                               self.captcha_entry.get(),
                                                               self.captcha_entry.get_captcha())

    def  logic_response(self):
        try:
            result = self.entry_sender()
            if result.success:
                Messagebox.show_info(title="Register Success!",message=result.message)
                self.view_manager.show_frame("EmployeeManagementFrame")

            else:
                self.captcha_entry.refresh_captcha()
                Messagebox.show_error(title="Error",message=result.message)

        except ApplicationException as e:
            self.captcha_entry.refresh_captcha()
            Messagebox.show_error(title="Register Error!",message=str(e))