from Data.SQLServerRepository.main_repositpry import MainRepository

class OtpRepository(MainRepository):

    def insert_code(self,email,code,date) -> None:
        def operation(cursor):
            query = '''
                    INSERT INTO dbo.UserOTP(
                               Code,
                               DateSent,
                               Email)
                         VALUES(?,?,?)'''
            cursor.execute(query, (code,date,email))

        return self.execute(operation)

    def get_code_by_email(self,email):
        def operation(cursor):
            query = '''
                          SELECT TOP 1 
                          Code,DateSent
                          FROM [dbo].[UserOTP]
                          Where Email = ? 
                          order by DateSent DESC 
                        '''
            cursor.execute(query, (email,))
            row = cursor.fetchone()
            if row:
                print(type(row[1]))
                return row[0],row[1]
            else:
                return None,None

        return self.execute(operation)