class Check:

    a = 12

    def chk_meth(self):
        obj.a = 13
        
obj = Check()
obj.chk_meth()
print(obj.a)