from ttkbootstrap import Frame, Button
from Presentation.Desktop.UiComponents.confirm_code import ConfirmCode
from Presentation.Desktop.UiComponents.frame_switches import RegisterSwitch
from Presentation.Desktop.UiComponents.back_btn import BackBtn
from Presentation.Desktop.UiComponents.countdown_timer import Timer
from ttkbootstrap.dialogs import Messagebox


class Part2(Frame):

    size = (500,350)

    def __init__(self,parent,manager,logic):
        super().__init__(parent)
        self.manager = manager
        self.register = parent
        self.employee_business = logic

        self.columnconfigure((0, 1, 2), weight=1)

        self.back_btn = BackBtn(self,self.back_btn)
        self.back_btn.grid(row=0,column=0,padx=5,pady=5,sticky='w')

        self.code_entry = ConfirmCode(self)
        self.code_entry.grid(row=1, column=1, pady=(20, 0), sticky='w')

        self.send_code_btn = Button(self, text="Send Code", bootstyle="primary-outline", command=self.send_code_to_email)
        self.send_code_btn.grid(row=1 ,column=1,pady=(20,0),ipadx=5, sticky='e')

        self.submit_btn = Button(self, text="Submit", bootstyle="success-outline", command=self.logic_response)
        self.submit_btn.grid(row=2, column=1, pady=(20, 0),ipadx=5, sticky='e')

        self.timer = Timer(self,self.send_code_btn)
        self.timer.grid(row=2,column=1,pady=(20,0),sticky='w')

        self.login = RegisterSwitch(self, command=self.manager.login_frame)
        self.login.grid(row=4, column=1, pady=(20, 0), sticky='w')

    def set_employee_values(self,employee):
        self.employee_values = employee

    def send_code_to_email(self):
        self.employee_business.send_code(self.employee_values.email)
        self.timer.start()

    def insert_response(self):
        result  =self.employee_business.insert_to_db(self.employee_values.first_name,self.employee_values.last_name,
                                                  self.employee_values.username,self.employee_values.email,
                                                  self.employee_values.password,self.employee_values.number)

        if result.success:
            self.manager.login_frame()
            Messagebox.show_info(title="Success!",message=result.message)
            self.destroy()

    def logic_response(self):
        user_code = self.code_entry.get()
        result =self.employee_business.code_match_check(user_code,self.employee_values.email)
        if result.success:
            self.insert_response()
        else:
            Messagebox.show_error(title="Error",message=result.message)

    def back_btn(self):
        self.register.show("p1")
        self.destroy()
