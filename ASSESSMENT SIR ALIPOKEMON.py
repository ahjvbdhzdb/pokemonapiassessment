import tkinter as tk
import requests

class PokemonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pokémon Search App")
        self.root.geometry("500x350")

        # Title
        self.title_label = tk.Label(root, text="Pokémon Search", font=("Arial", 16))
        self.title_label.pack(pady=10)

        # Entry
        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=5)

        # Button
        self.search_button = tk.Button(
            root, text="Search Pokémon", command=self.search_pokemon
        )
        self.search_button.pack(pady=10)

        # Output box
        self.result_text = tk.Text(root, height=10, width=55)
        self.result_text.pack(pady=10)

    def search_pokemon(self):
        """Gets user input and starts API request"""
        pokemon_name = self.entry.get().strip().lower()
        self.result_text.delete("1.0", tk.END)

        if not pokemon_name:
            self.result_text.insert(tk.END, "Please enter a Pokémon name.")
            return

        data = self.fetch_pokemon_data(pokemon_name)
        self.display_results(data)

    def fetch_pokemon_data(self, pokemon_name):
        """Fetch Pokémon data from PokéAPI"""
        url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException:
            return None

    def display_results(self, data):
        """Displays Pokémon data in the GUI"""
        if data is None:
            self.result_text.insert(tk.END, "Pokémon not found. Try another name.")
            return

        name = data["name"].capitalize()
        height = data["height"]
        weight = data["weight"]
        types = ", ".join(t["type"]["name"] for t in data["types"])

        output = (
            f"Name: {name}\n"
            f"Height: {height}\n"
            f"Weight: {weight}\n"
            f"Type(s): {types}"
        )

        self.result_text.insert(tk.END, output)


# Run Application
if __name__ == "__main__":
    root = tk.Tk()
    app = PokemonApp(root)
    root.mainloop()