class Restaurant:
    def __init__(self, res_name , cuisine_type, rating = 0 ):
        self.res_name = res_name
        self.cuisine_type = cuisine_type
        self.rating = rating
    def describe_restaurant(self):
        print( "Название ресторана: ", self.res_name)
        print("Тип кухни: ", self.cuisine_type)
        print("Рейтинг:", self.rating)
    def open_reataurant(self):
        print("Ресторан открыт :3")
    def update(self, new_rating):
        if 0 <= new_rating <= 5:
            self.rating = new_rating
            print("Рейтинг обновлен :>")
        else:
            print("Такого рейтинга быть не может >:(")
Res = Restaurant("Tao", "Азиатская",4.9)
Res.describe_restaurant()
Res.update(4.8)
Res.describe_restaurant()

