import tkinter as tk
import requests
import time
import os


def getweather(event=None):
    city = textfield.get()

    API_KEY = os.getenv("API_KEY")

    if not API_KEY:
        label1.config(text="API Key Missing")
        label2.config(text="Set API_KEY as environment variable")
        return

    api = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(api)
        response.raise_for_status()
        json_data = response.json()

        condition = json_data['weather'][0]['main']
        temp = json_data['main']['temp']
        min_temp = json_data['main']['temp_min']
        max_temp = json_data['main']['temp_max']
        pressure = json_data['main']['pressure']
        humidity = json_data['main']['humidity']
        wind = json_data['wind']['speed']

        sunrise = time.strftime("%I:%M:%S", time.localtime(json_data['sys']['sunrise']))
        sunset = time.strftime("%I:%M:%S", time.localtime(json_data['sys']['sunset']))

        final_info = f"{condition}\n{temp} °C"

        final_data = (
            f"\nMax Temp: {max_temp}"
            f"\nMin Temp: {min_temp}"
            f"\nPressure: {pressure}"
            f"\nHumidity: {humidity}"
            f"\nWind Speed: {wind}"
            f"\nSunrise: {sunrise}"
            f"\nSunset: {sunset}"
        )

        label1.config(text=final_info)
        label2.config(text=final_data)

    except requests.exceptions.HTTPError:
        label1.config(text="City Not Found")
        label2.config(text="Please enter valid city name")
    except Exception as e:
        label1.config(text="Error")
        label2.config(text=str(e))


# Main Window
canvas = tk.Tk()
canvas.geometry("600x500")
canvas.title("Weather App")

f = ("Poppins", 15, "bold")
t = ("Poppins", 35, "bold")

textfield = tk.Entry(canvas, font=t)
textfield.pack(pady=20)
textfield.focus()

textfield.bind('<Return>', getweather)

label1 = tk.Label(canvas, font=t)
label1.pack()

label2 = tk.Label(canvas, font=f)
label2.pack()

canvas.mainloop()
