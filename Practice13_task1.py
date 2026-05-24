class Restaurant:
    def __init__(self, res_name , cuisine_type):
        self.res_name = res_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print( "Название ресторана: ", self.res_name)
        print("Тип кухни: ", self.cuisine_type)
    def open_reataurant(self):
        print("Ресторан открыт :3")
NewRestaurant = Restaurant("Tao", "Азиатская")
print("Название ресторана:", NewRestaurant.res_name)
print("Тип кухни:", NewRestaurant.cuisine_type)
NewRestaurant.describe_restaurant()
NewRestaurant.open_reataurant()