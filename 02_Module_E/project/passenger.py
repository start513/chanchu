class Passenger:
    def passenger_age_validate(self, age):
        #fix_7
        if age<0:
            return "年龄无效"
        #fix_6
        if age < 2:
            #fix_8
            return "婴儿"
        elif age <= 12:
            return "儿童"
        else:
            return "成人"