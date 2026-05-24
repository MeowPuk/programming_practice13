class Restaurant:
    def __init__(self, res_name , cuisine_type):
        self.res_name = res_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print( "Название ресторана: ", self.res_name)
        print("Тип кухни: ", self.cuisine_type)
    def open_reataurant(self):
        print("Ресторан открыт :3")
Res1 = Restaurant("Tакояки", "Азиатская")
Res2 = Restaurant("FermA", "Итальянская")
Res3 = Restaurant("Alice Garden", "Европейская")
Res1.describe_restaurant()
Res2.describe_restaurant()
Res3.describe_restaurant()