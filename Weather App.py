import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt
from requests import RequestException

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel('Enter City Name: ', self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton('Get Weather!', self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Logan\'s Weather App')

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName('city_label')
        self.city_input.setObjectName('city_input')
        self.get_weather_button.setObjectName('get_weather_button')
        self.temperature_label.setObjectName('temperature_label')
        self.emoji_label.setObjectName('emoji_label')
        self.description_label.setObjectName('description_label')

        self.setStyleSheet("""
            QLabel, QPushButton{
                font-family: arial;
            }
            QLabel#city_label{
                font-size: 40px;
                font-style: italic;
            }
            QLineEdit#city_input{
                font-size: 40px;
                min-height: 50px;
            }
            QPushButton#get_weather_button{
                font-size: 30px;
                font-weight: bold;
            }
            QLabel#temperature_label{
                font-size: 75px;
            }
            QLabel#emoji_label{
                font-size: 100px;
                font-family: Segoe, UI Emoji, Apple Color Emoji, sans-serif;
            }
            QLabel#description_label{
                font-size: 50px;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):

        api_key = 'fca292ac896e6ae5291d4d3c28b90d3b'
        city = self.city_input.text()
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}'

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data['cod'] == 200:
                self.display_weather(data)
        except requests.exceptions.HTTPError as http_error:
            # HTTPError is if the request returns an error code between 400 and 599. This is inside of the request module.
            match response.status_code:
                case 400:
                    self.display_error('Bad request:\nPlease check your input.')  # If the request returns 400, it means it is a "Bad Request," and we will print this message.

                case 401:
                    self.display_error('Unauthorized:\nInvalid API Key.')  # If the request returns 401, it means it is you are unauthorized because of an invalid API Key, and we will print this message.

                case 403:
                    self.display_error('Forbidden:\nAccess Denied.')  # If the request returns 403, it means access is denied,and we will print this message.

                case 404:
                    self.display_error('Not Found:\nCity not found.')  # If the request returns 404, it means the place entered is not found, and we will print this message.

                case 500:
                    self.display_error('Internal Server Error:\nPlease try again later')  # If the request returns 500, it means it is an internal server error, and we will print this message.

                case 502:
                    self.display_error('Bad Gateway:\nInvalid response from the server.')  # If the request returns 502, it means the server working as a gateway to get a response needed to handle the request got an invalid response, and we will print this message.

                case 503:
                    self.display_error('Service Unavailable:\nServer is down.')  # If the request returns 503, it means the server is down, and we will print this message.

                case 504:
                    self.display_error('Gateway Timeout:\nNo response from the server.')  # If the request returns 504, it means the server acting as a gateway cannot get a response in time, and we will print this message.

                case _:
                    self.display_error(f'HTTP error occurred:\n{http_error}')  # If it is an unknown error we will print this message referencing the specific error.

        except requests.exceptions.ConnectionError:
            self.display_error('Connection Error:\nCheck your internet connection.')  # If the connection is lost

        except requests.exceptions.Timeout:

            self.display_error('Timeout Error:\nThe request timed out.')  # If the request times out

        except requests.exceptions.TooManyRedirects:

            self.display_error('Too many redirects:\nCheck the url.')  # If there are too many redirects

        except requests.exceptions.RequestException as req_error:
          # This can be due to network problems, invalid °urls, etc. This is a last resort if there is an error that is not one of the previous ones.

            self.display_error(f'Request Error:\n{req_error}')

        # All of the self.display_error() parts is so that the error prints inside of our app rather than in our python environment.

    def display_error(self, message):
        self.temperature_label.setStyleSheet('font-size: 30px;')
        self.temperature_label.setText(message)
        self.emoji_label.clear()

        self.description_label.clear()

    def display_weather(self, data):
        self.temperature_label.setStyleSheet('font-size: 75px;')

        temperature_k = data['main']['temp']
        temperature_f = (temperature_k * 9/5) - 459.67

        weather_id = data['weather'][0]['id']
        weather_description = data['weather'][0]['description']

        self.temperature_label.setText(f'{temperature_f:.0f}°F')
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_description)

    @staticmethod
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return '⛈️'
        elif 300 <= weather_id <= 321:
            return '🌤️'
        elif 500 <= weather_id <= 531:
            return '🌧'
        elif 600 <= weather_id <= 622:
            return '🌨️'
        elif 701 <= weather_id <= 741:
            return '😶‍🌫️'
        elif weather_id == 762:
            return '🌋'
        elif weather_id == 771:
            return '💨'
        elif weather_id == 781:
            return '🌪️'
        elif weather_id == 800:
            return '☀️'
        elif 801 <= weather_id <= 804:
            return '☁️'
        else:
            return ''

if __name__ == '__main__':
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())