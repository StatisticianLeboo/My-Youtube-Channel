class AppWindow:
    def __init__(self, title, width, height):
        self.title = title
        self.width = width
        self.height = height

    def render(self):
        return f"Rendering window '{self.title}' at {self.width}x{self.height}."
    
    
# WeatherApp inherits from AppWindow using `class Child(Parent):`
class WeatherAppWindow(AppWindow):
    def __init__(self, title, width, height, city_location):
        # `super()` calls the parent class constructor to handle title, width, height
        super().__init__(title, width, height)
        self.city_location = city_location  # New specialized attribute

    # Overriding / adding specialized methods for our weather app
    def fetch_weather_forecast(self):
        return f"Fetching live meteorological data for {self.city_location}..."

# Testing inheritance:
my_weather_app = WeatherAppWindow("Kioo Weather Desktop", 1024, 768, "Nairobi")
print(my_weather_app.render())                # Inherited from AppWindow!
print(my_weather_app.fetch_weather_forecast()) # Unique to WeatherAppWindow!
print()