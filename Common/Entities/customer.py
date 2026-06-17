

class Customer:
    def __init__(self,id_,f_name,l_name,email,national_code):
        self.id = id_
        self.first_name = f_name
        self.last_name = l_name
        self.email = email
        self.national_code = national_code


    def get_full_name(self):
        return self.first_name + ' ' + self.last_name