class India:
    def capital(self):
        print("New Delhi")
    def language(self):
        print("Hindi")
    def type(self):
        print("Developing Country")
class USA:
    def capital(self):
        print("Washington, D.C.")
    def language(self):
        print("English")
    def type(self):
        print("Developed Country")
class Canada:
    def capital(self):
        print("Ottawa")
    def language(self):
        print("English and French")
    def type(self):
        print("Developed Country")
obj_india = India()
obj_usa = USA()
obj_canada = Canada()
for country in (obj_india, obj_usa, obj_canada):
    country.capital()
    country.language()
    country.type()