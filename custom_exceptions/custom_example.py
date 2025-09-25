class Type_Exception(TypeError):


    def __init__(self,message, statuscode):
        self.message = message
        self.statuscode = statuscode
        super().__init__(self.message, self.statuscode)