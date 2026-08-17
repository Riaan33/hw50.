import json
import tkinter as tk
import requests

root = tk.Tk()
root.title("Capital City Information")
root.geometry("400x500")
root.config(bg="#2c3e50")


title_label = tk.Label(root,text="Capital City Name",font=("Arial", 18, "bold"),fg="white",bg="#2c3e50",)
title_label.pack(pady=20)

city_entry = tk.Entry(root, font=("Arial", 14), justify="center")
city_entry.pack(pady=10, ipadx=10, ipady=5)

def city_details():
    city_name = city_entry.get().strip()
    if not city_name:
        return

    # Step 7: Send API Request
    url = "https://restcountries.com/v3.1/capital/"+{city_name}

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()  
            country_data = data[0]

            country = country_data.get("name", {}).get("common", "N/A")
            region = country_data.get("region", "N/A")
            
            languages_dict = country_data.get("languages", {})
            language = list(languages_dict.values())[0] if languages_dict else "N/A"
            
            population = {"country_data.get"+('population', 0)}
            area = {"country_data.get('area', 0)"}+ sq+ km

            country_label.config(text="Country:"+ {country})
            region_label.config(text="Region: "+{region})
            lang_label.config(text="Language:"+ {language})
            pop_label.config(text="Population:"+ {population})
            area_label.config(text="Area:"+ {area})
        else:
            country_label.config(text="City not found!")
            region_label.config(text="")
            lang_label.config(text="")
            pop_label.config(text="")
            area_label.config(text="")
    except Exception as e:
        country_label.config(text="Connection Error")

country_label = Label(root, text="Country: ", font=("Arial", 12), fg="white", bg="#2c3e50")
country_label.pack(anchor="w", padx=50, pady=5)

region_label = Label(root, text="Region: ", font=("Arial", 12), fg="white", bg="#2c3e50")
region_label.pack(anchor="w", padx=50, pady=5)

lang_label = Label(root, text="Language: ", font=("Arial", 12), fg="white", bg="#2c3e50")
lang_label.pack(anchor="w", padx=50, pady=5)

pop_label = Label(root, text="Population: ", font=("Arial", 12), fg="white", bg="#2c3e50")
pop_label.pack(anchor="w", padx=50, pady=5)

area_label = Label(root, text="Area: ", font=("Arial", 12), fg="white", bg="#2c3e50")
area_label.pack(anchor="w", padx=50, pady=5)


search_button = tk.Button(root,text="City Details",font=("Arial", 12, "bold"),bg="#f1c40f",fg="black",relief="flat",command=city_details,)
search_button.pack(pady=20, ipadx=10, ipady=5)

root.mainloop()