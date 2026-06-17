from Business import otp_manager
from Presentation.Desktop.Frames.home_page import HomePage
from Presentation.Desktop.Frames.my_profile import MyProfile
from Presentation.Desktop.Frames.Account.account_management import AccountManagement
from Presentation.Desktop.Frames.Transaction.transaction import Transaction
from Presentation.Desktop.Frames.edit_frame import EditFrame
from Presentation.Desktop.Frames.Register.register import Register
from Presentation.Desktop.Frames.login import Login
from Presentation.Desktop.Frames.Transaction.withdraw_frame import Withdraw
from Presentation.Desktop.Frames.Transaction.deposit_frame import Deposit
from Presentation.Desktop.Frames.Transaction.ask_transaction_type_frame import TransactionTypeFrame
from Presentation.Desktop.Frames.Account.create_account_frame import CreateAccountFrame
from Presentation.Desktop.Frames.employee_management import EmployeeManagement


class ViewManager:
    def __init__(self,window,register_logic,login_logic,transaction_logic,account_logic,edit_business,employee_business):
        self.current_frame = None
        self.application_window = window
        self.register_logic= register_logic
        self.login_logic = login_logic
        self.transaction_logic = transaction_logic
        self.account_logic = account_logic
        self.otp_manager  = otp_manager
        self.edit_business = edit_business
        self.employee_business = employee_business

    def set_current_employee(self,employee):
        self.employee = employee

    def set_account(self,account):
        self.account = account

    def add_frame(self, class_frame, width, height,*args,**kwargs):
        if self.current_frame :
            self.current_frame.destroy()
            self.current_frame = None

        new_frame = class_frame(self.application_window,*args,**kwargs)


        new_frame .grid(row=1, column=1, sticky='nsew')
        self.current_frame =new_frame
        new_frame .tkraise()
        self.application_window.resize(width,height)

    def login_frame(self):
        self.add_frame(Login,500, 400,self.login_logic,self)

    def register_frame(self):
        self.add_frame(Register,600,700,self.register_logic, self)

    def home_page_frame(self):
        self.add_frame(HomePage,1300,500,self,self.employee)

    def profile_frame(self):
        self.add_frame(MyProfile,900,500,self,self.employee,self.register_logic)

    def account_management_frame(self):
        self.add_frame(AccountManagement,1300,500,self,self.account_logic,self.employee)

    def transaction_frame(self):
        self.add_frame(Transaction,1300,500,self,self.transaction_logic,self.account)

    def edit_frame(self):
        self.add_frame(EditFrame,900,500,self,self.edit_business,self.employee)

    def ask_transaction_type_frame(self):
        self.add_frame(TransactionTypeFrame,500,500,self)

    def withdraw_frame(self):
        self.add_frame(Withdraw,500,500,self,self.transaction_logic,self.account)

    def deposit_frame(self):
        self.add_frame(Deposit,500,500,self,self.transaction_logic,self.account)

    def create_customer_account_frame(self,customer,is_edit):
        self.add_frame(CreateAccountFrame,600,400,self,self.account_logic,customer,is_edit)

    def employee_management_frame(self):
        self.add_frame(EmployeeManagement,1300,500,self,self.employee_business,self.employee)