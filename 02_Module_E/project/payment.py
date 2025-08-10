class Payment:
    def payment_amount_validate(self, amount):
        #fix_8
        if amount > 0 and type(amount)==int:
            return True
        else:
            return False