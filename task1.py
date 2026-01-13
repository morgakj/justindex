class buyingCart:
    def __init__(self, name,location, balance):
        self.name = name
        self.location = location
        self. balance= balance

    def purchase(self, item, amount):
        if amount >self.balance:
            return "insufficient balance"
        else:
            self.balance -= amount
            return f"product {item } was purchase successfully , at the cost of {amount:,}" 

    def checkBalance(self):

        return f" the remaining bal is :{self.balance:,}"
        
justice =buyingCart("yusuf justice","Tudun - Wada jos",10000)

yusuf = buyingCart("morgak jay","Abraham taiwo",2900)
print(justice)

print(justice.purchase("canvase",3000))
print(yusuf.purchase("car",2000))

print(justice.__dict__)
print(yusuf.__dict__)

print(justice.checkBalance())
print(yusuf.checkBalance())

