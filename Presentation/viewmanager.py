from Presentation.Desktop.Frames.home_page import HomePage
from Presentation.Desktop.Frames.my_profile import MyProfile
from Presentation.Desktop.Frames.Account.account_management import AccountManagement
from Presentation.Desktop.Frames.Transaction.transaction import Transaction
from Presentation.Desktop.Frames.register_frame import RegisterFrame
from Presentation.Desktop.Frames.login import Login
from Presentation.Desktop.Frames.Transaction.withdraw_frame import Withdraw
from Presentation.Desktop.Frames.Transaction.deposit_frame import Deposit
from Presentation.Desktop.Frames.Transaction.ask_transaction_type_frame import TransactionTypeFrame
from Presentation.Desktop.Frames.Account.create_account_frame import CreateAccountFrame
from Presentation.Desktop.Frames.employee_management import EmployeeManagement


class ViewManager:
    def __init__(self,window,container):
        self.current_frame = None
        self.application_window = window
        self.container = container

        self.FRAMES = {
            "LoginFrame":lambda parent,vm :Login(parent,vm,container.login_business),
            "RegisterFrame":lambda parent,vm :RegisterFrame(parent,vm,container.register_business),
            "AccountManagementFrame":lambda parent,vm :AccountManagement(parent,vm,container.account_business,container.current_user),
            "EmployeeManagementFrame":lambda parent,vm :EmployeeManagement(parent,vm,container.employee_business,container.current_user),
            "TransactionFrame":lambda parent,vm,*args :Transaction(parent,vm,container.transaction_business,*args),
            "ProfileFrame":lambda parent,vm,*args :MyProfile(parent,vm,container.employee_business,container.current_user),
            "HomePageFrame":lambda parent,vm,*args:HomePage(parent,vm,container.current_user),


        }

    def set_current_user(self,user):
        self.container.current_user = user


    def show_frame(self,frame_name,*args):
        if self.current_frame :
            self.current_frame.destroy()
            self.current_frame = None
        class_frame = self.FRAMES[frame_name]

        self.current_frame = class_frame(self.application_window,self,*args)
        self.current_frame.grid(row=0,column=0,sticky='nsew')
        self.current_frame.tkraise()

    def create_child(self,parent):
        vm = ViewManager(parent,self.container)
        vm.parent = self
        return vm


    # def login_frame(self):
    #     self.add_frame(Login,500, 400,self.login_logic,self)
    #
    # def register_frame(self):
    #     self.add_frame(Register,600,700,self.register_logic, self)
    #
    # def home_page_frame(self):
    #     self.add_frame(HomePage,1300,500,self,self.employee)
    #
    # def profile_frame(self):
    #     self.add_frame(MyProfile,900,500,self,self.employee,self.register_logic)
    #
    # def account_management_frame(self):
    #     self.add_frame(AccountManagement,1300,500,self,self.account_logic,self.employee)
    #
    # def transaction_frame(self):
    #     self.add_frame(Transaction,1300,500,self,self.transaction_logic,self.account)
    #
    # def edit_frame(self):
    #     self.add_frame(EditFrame,900,500,self,self.edit_business,self.employee)
    #
    # def ask_transaction_type_frame(self):
    #     self.add_frame(TransactionTypeFrame,500,500,self)
    #
    # def withdraw_frame(self):
    #     self.add_frame(Withdraw,500,500,self,self.transaction_logic,self.account)
    #
    # def deposit_frame(self):
    #     self.add_frame(Deposit,500,500,self,self.transaction_logic,self.account)
    #
    # def create_customer_account_frame(self,customer,is_edit):
    #     self.add_frame(CreateAccountFrame,600,400,self,self.account_logic,customer,is_edit)
    #
    # def employee_management_frame(self):
    #     self.add_frame(EmployeeManagement,1300,500,self,self.employee_business,self.employee)