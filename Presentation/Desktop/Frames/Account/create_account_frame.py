from ttkbootstrap.dialogs import Messagebox
from ttkbootstrap import Frame, Button,Entry,Label,Combobox
from Common.enums.SearchEnums.customer_search_type import CustomerSearchEnum
from Common.DTO.account_dto import AccountDTO
from Presentation.Desktop.UiComponents.email import Email
from Presentation.Desktop.UiComponents.full_name import FullName
from Presentation.Desktop.UiComponents.amount import Amount
from Common.enums.SearchEnums.account_search_type import AccountSearchType
from Presentation.Desktop.UiComponents.back_btn import BackBtn
from Presentation.Desktop.UiComponents.confirm_code import ConfirmCode
from Presentation.Desktop.UiComponents.countdown_timer import Timer
from Common.DTO.customer_dto import CustomerDTO



class CreateAccountFrame(Frame):
    def __init__(self,parent,manager,logic,customer_full_name,is_edit):
        super().__init__(parent)

        self.manager = manager
        self.account_business = logic
        self.is_edit = is_edit

        self.customer_full_name = customer_full_name

        self.grid_columnconfigure((0,3),weight = 1)
        self.grid_columnconfigure((1,2),weight = 2)


        self.back_btn = BackBtn(self,command=self.back_btn)
        self.back_btn.grid(row=0,column=0,padx=10,pady=10,sticky="w")

        self.value_getter_widget(customer_full_name,is_edit)

    def value_getter_widget(self, customer_full_name, is_edit):

        self.full_name = FullName(self)
        self.full_name.grid(row=0,column=1,columnspan=2,padx=10,pady=10,sticky="ew")

        Label(self, text="Customer Email", foreground="gray").grid(column=1, row=2, padx=10, pady=5, sticky='w')
        self.email = Email(self)
        self.email.grid(row=3,column=1,padx=10,pady=(0,10),sticky="ew")

        Label(self, text="Customer National Code", foreground="gray").grid(column=2, row=2, padx=10, pady=5, sticky='w')
        self.national_code = Entry(self,bootstyle="primary")
        self.national_code.grid(row=3, column=2, pady=(0,10), padx=5, sticky='we')

        Label(self, text="Account Number", foreground="gray").grid(column=1, row=4, padx=5, pady=5, sticky='w')
        self.account_number = Entry(self,bootstyle="primary")
        self.account_number.grid(row=5,column=1,padx=5,pady=(0,10),sticky="we")

        self.account_types_combo = Combobox(self,state="readonly",bootstyle="primary",values=["1-Credit","2-Debit","3-Currency"])
        self.account_types_combo.grid(row=6,column=1,padx=5,pady=(0,10),sticky="ew")
        self.account_types_combo.current(0)

        self.amount_entry = Amount(self)

        self.submit_btn = Button(self,text="Submit",bootstyle="success-outline",command=self.logic_response)
        self.submit_btn.grid(row=8, column=2, padx=5, pady=10, sticky='e')


        self.send_code_btn = Button(self,text="Send Code",bootstyle="primary",command=self.send_code)

        self.confirm_code_entry = ConfirmCode(self)

        self.timer = Timer(self,button=self.send_code_btn)


        if is_edit and customer_full_name:
            customer = self.account_business.get_customer(CustomerSearchEnum.BY_FULL_NAME,customer_full_name)
            self.full_name.f_name.delete(0, 'end')
            self.full_name.l_name.delete(0, 'end')
            self.email.email_entry.delete(0, 'end')
            self.national_code.delete(0, 'end')

            self.full_name.f_name.insert(0, customer.first_name)
            self.full_name.l_name.insert(0, customer.last_name)
            self.email.email_entry.insert(0, customer.email)
            self.national_code.insert(0, customer.national_code)

            self.account_types_combo.grid(row=5,column=2,padx=5,pady=(0,10),sticky="ew")
            full_name = [customer.first_name,customer.last_name]
            self.account = self.account_business.get_account(AccountSearchType.BY_OWNER_FULLNAME,full_name)

            self.account_number.delete(0,"end")

            self.account_number.insert(0,self.account.account_number)
            self.account_types_combo.set(f"{self.account.account_type.value}-{self.account.account_type.name}")

        else:

            self.account_number.delete(0,"end")
            self.account_number.insert(0,self.account_business.generate_account_number())
            Label(self, text="Initial Balance", foreground="gray").grid(column=2, row=4, padx=5, pady=5, sticky='w')

            self.amount_entry.grid(row=5, column=2, pady=(0, 10), padx=5, sticky='we')

    def account_sender(self):
        account_number = self.account_number.get()
        account_type = int(self.account_types_combo.get().split("-")[0])
        amount = float(self.amount_entry.get())
        account = AccountDTO(account_number,account_type,amount)

        if not self.is_edit:
            return self.account_business.validate_account_info(account)
        else:
            return self.account_business.validate_edited_account_info(account)

    def customer_sender(self):
        national_code = self.national_code.get()
        email = self.email.get()
        f_name = self.full_name.f_name.get()
        l_name = self.full_name.l_name.get()
        customer = CustomerDTO(f_name,l_name,email,national_code)
        if not self.is_edit:
            return self.account_business.validate_customer_info(customer)
        else:
            return self.account_business.validate_edited_customer_info(customer)


    def send_code(self):
        self.account_business.send_code(self.email.get())
        self.timer.start()


    def logic_response(self):
        account_result = self.account_sender()
        customer_result = self.customer_sender()
        if not account_result.success:
            Messagebox.show_error(title="Error",message=account_result.message)
        elif not customer_result.success:
            Messagebox.show_error(title="Error",message=customer_result.message)
        else:
            self.set_entries_readonly()
            self.send_code()
            self.grid_btn_and_entries()

    def back_btn(self):
        self.manager.account_management_frame()
        self.destroy()

    def grid_btn_and_entries(self):
        self.send_code_btn.grid(row=7, column=2, padx=10, pady=10, sticky='we')
        self.confirm_code_entry.grid(row=7, column=1, padx=10, pady=10, sticky='ew')
        self.timer.grid(row=8, column=1, padx=10, pady=10, sticky='we')
        self.submit_btn.config(command=self.code_response)

    def code_response(self):
        code = self.confirm_code_entry.get()
        email = self.email.get()
        result = self.account_business.code_match_check(code,email)
        if not result.success:
            Messagebox.show_error(title="Error",message=result.message)
        else:
            self.insert()

    def set_entries_readonly(self):
        self.full_name.f_name.config(state="readonly")
        self.full_name.l_name.config(state="readonly")
        self.email.email_entry.config(state="readonly")
        self.national_code.config(state="readonly")
        self.account_number.config(state="readonly")
        self.account_types_combo.config(state="readonly")
        self.amount_entry.amount_entry.config(state="readonly")

    def insert(self):
        f_name  = self.full_name.f_name.get()
        l_name = self.full_name.l_name.get()
        national_code = self.national_code.get()
        email = self.email.get()
        account_number = self.account_number.get()
        account_type =int(self.account_types_combo.get().split("-")[0])
        initial_balance = float(self.amount_entry.get())

        if not self.is_edit:
            customer_result = self.account_business.insert_customer(f_name,l_name,national_code,email,)
            self.account_business.insert_account(account_number,customer_result.data.id,account_type,initial_balance)

            Messagebox.show_info(title="Success", message="Account Created successfully")
            self.destroy()
            self.manager.account_management_frame()

        else:
            customer = self.account_business.get_customer(CustomerSearchEnum.BY_FULL_NAME, self.customer_full_name)
            self.account_business.update_customer(customer.id,f_name,l_name,national_code,email)
            self.account_business.update_account(self.account.id,account_number,account_type)

            Messagebox.show_info(title="Success", message="Account Updated successfully")
            self.destroy()
            self.manager.account_management_frame()
