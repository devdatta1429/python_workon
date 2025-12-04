##class bank:
##    bname= 'sbi'
##    mbl = 'bangal'
##    ceo = "yash"
##    
##c1=bank()
##c1.name = 'aadesh'
##c1.phone = '7666386594'
##c1.bal = 20000
##
##c2=bank()
##c2.name = 'vdesh'
##c2.phone = '9309723151'
##c2.bal = 30000
##
##
##########################################################################
#create a class minimum 2 classmembers and 5 object members for 3 object
##class medical:
##    owner ='bhavesh'
##    helper = 'bhavesh jr'
##
##c1 = medical()
##c2 = medical()
##c3 = medical()
##c4 = medical()
##c5 = medical()
##
##c2.name = 'bhavesh1'
##c2.add ='mumbai'
##c2.sale = 20000
##
##c3.name = 'bhavesh2'
##c3.add ='kanjur'
##c3.sale = 20000
##
##c4.name = 'aadesh'
##c4.add ='dombivali'
##c4.sale = 20000
##
##c5.name = 'aadesh 2'
##c5.add ='pune'
##c5.sale = 20000

############################################################################
###
##class bank:
##    owner ='bhavesh'
##    helper = 'bhavesh jr'
##
##c1 = bank()
##c2 = bank()
##c3 = bank()
##c4 = bank()
##c5 = bank()
##
##def int_data(c ,name , phno,balance):
##    c.name=name
##    c.phno=phno
##    c.balance=balance
##int_data(c1,'vdesh',7666386594,2000)
##int_data(c2,'aadesh',9309723151,5000)

############################################################################
###
##class bank:
##    owner ='bhavesh'
##    helper = 'bhavesh jr'
##    def int_data(c ,name , phno,balance):
##        c.name=name
##        c.phno=phno
##        c.balance=balance
##    def greet(c):
##        return "happy diwali"
##
##        
##c1 = bank()
##c2 = bank()
##c3 = bank()
##c4 = bank()
##c5 = bank()
##
##
##c1.int_data('vdesh',7666386594,2000)
##c2.int_data('aadesh',9309723151,5000)


##########################################################################
#
##class bank:
##    owner ='bhavesh'
##    helper = 'bhavesh jr'
##    def __init__(c ,name , phno,balance):
##        c.name=name
##        c.phno=phno
##        c.balance=balance
##
##
##c1 = bank('vdesh',7666386594,2000)
##c2 = bank('aadesh',9309723151,5000)

##########################################################################
#
class bank:
    ceo ='bhavesh'
    helper = 'bhavesh jr'
    def __init__(self ,name , phno,balance):
        self.name=name
        self.phno=phno
        self.balance=balance
    def update_no(self, new_phno):
        self.phno = new_phno
        return 'phno is updated'
    @classmethod
    def ch_ceo(cls,new_ceo):
        print(cls)
        cls.ceo= new_ceo


c1 = bank('vdesh',7666386594,2000)
c2 = bank('aadesh',9309723151,5000)


