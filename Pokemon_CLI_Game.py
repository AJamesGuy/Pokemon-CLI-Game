import requests
import random

def get_pokemon_data(pokemon_identifier):
    """
    Get Pokemon data from PokeAPI and extract game-relevant information
    
    Args:
        pokemon_identifier: Pokemon name (str) or ID (int)
    
    Returns:
        dict: Pokemon information with keys: name, id, hp, attack, sprite_url, type
        None: if Pokemon not found or error occurred
    """
    
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_identifier}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        pokemon_info = {
            'name': data['name'],
            'id': data['id'],
            'hp': data['stats'][0]['base_stat'],
            'attack': data['stats'][1]['base_stat'],
            'type': data['types'][0]['type']['name'],
            'sprite_url': data['sprites']['front_default']
        }
        return pokemon_info
    return None

class Pokemon:
    def __init__(self, name, id, hp, attack, sprite_url, type):
        self.name = name
        self.id = id
        self.hp = hp
        self.attack = attack
        self.sprite_url = sprite_url
        self.type = type
        self.wild_pokemon = None

    def info(self):
        print(f"=============== {self.name}'s Info ===============")
        print(f"ID: {self.id}")
        print(f"Stats: HP - {self.hp} Attack - {self.attack}")
        print(f"Type: {self.type}")
        print(f"Sprite: {self.sprite_url}")
        
    def go_hunting(self, player):
        """
        Player encounters a random wild Pokemon (ID 1-151)
        and can choose to catch or flee
        """
        
        # YOUR CODE HERE - Part 1: Generate Wild Pokemon
        # 1. Generate a random Pokemon ID between 1 and 151
        # 2. Use get_pokemon_data() to fetch the Pokemon info
        # 3. Create a Pokemon object from the data
        # 4. Store it in self.wild_pokemon
        wild_id = random.randint(1, 151)
        pokemon_data = get_pokemon_data(wild_id)
        if pokemon_data:
            self.wild_pokemon = Pokemon(**pokemon_data)
        else:
            print("Failed to find a wild Pokemon!")
            return

        # YOUR CODE HERE - Part 2: Encounter Menu
        # Display: "A wild {pokemon_name} appeared!"
        # Show the Pokemon's info using pokemon.info()
        # Show options: "1. Try to catch  2. Flee"
        # Get user input and call appropriate method
        
        print(f"A wild {self.wild_pokemon.name} appeared!")
        self.wild_pokemon.info()
        
        print("1. Try to catch  2. Flee")
        choice = input("Choose (1 or 2): ")
        
        if choice == '1':
            self.try_catch_pokemon(player)
        elif choice == '2':
            print("You fled from the battle!")
            self.wild_pokemon = None
        else:
            print("Invalid choice.")

    def try_catch_pokemon(self, player):
        """
        Attempt to catch the wild Pokemon
        Base catch rate: 25%
        """
        
        # YOUR CODE HERE
        # 1. Calculate catch probability (base rate: 50%)
        # 2. Generate random number (0-1)
        # 3. If successful:
        #    - Add Pokemon to player's collection
        #    - Clear wild_pokemon
        #    - Show success message
        # 4. If failed:
        #    - Show failure message
        # 5. Show the catch probability for debugging
        if not self.wild_pokemon:
            return

        catch_rate = 0.25
        print(f"\nThrowing a Poke Ball... (Catch chance: {int(catch_rate*100)}%)")

        if random.random() < catch_rate:
            if len(player.team) >= 6:
                print(f"Your team is full! {self.wild_pokemon.name} escaped!")
            else:
                player.team.append(self.wild_pokemon)
                print(f"You caught {self.wild_pokemon.name}!")
        else:
            print(f"Oh no! {self.wild_pokemon.name} escaped!")

        self.wild_pokemon = None

    def remove_pokemon_menu(self, player):
        """Allow player to remove Pokemon from their collection"""
        
        # YOUR CODE HERE
        # 1. Show current collection using player.show_collection()
        # 2. Get user input for which Pokemon to remove
        #hint: make sure to convert input number to a proper index (1 -> 0)
        # 3. Call player.remove_pokemon() with the index
        # 4. Handle invalid input gracefully
        if not player.team:
            print("Your team is empty!")
            return
        player.show_collection()
        pokemon_to_remove = int(input(f"\nSelect a pokemon to remove (1-{len(player.team)}): "))
        if 1 <= pokemon_to_remove <= len(player.team):
          player.remove_pokemon(pokemon_to_remove - 1)
        else:
          print("Invalid number!")

        
        
    
class Player:
  def __init__(self, name):
    self.name = name
    self.team = [] #List of pokemon objects No more than 6 at a time
  
  def add_pokemon(self, pokemon):
    '''Takes in a pokemon object and adds it to the team if there is room'''
    if len(self.team) < 6:
      self.team.append(pokemon)
      print(f"{pokemon.name} has been added to the team!")
      return
    else:
      print("The team is full, remove a pokemon to make space.")
    
  def remove_pokemon(self, index):
    """Remove a Pokemon from the collection by index"""
    if 0 <= index < len(self.team):
      pokemon = self.team.pop(index)
      print(f"{pokemon.name} has been released!")
      return pokemon
    else:
      print("Invalid Selection")
      return None
    
  def show_collection(self):
    print(f"\n{self.name}'s Pokemon Collection ({len(self.team)}/6):")
    if not self.team:
      print("(empty)")
    else:
      for i, p in enumerate(self.team, 1):
        print(f"  {i}. {p.name} (ID: {p.id}) - {p.type}")
  
  def choose_starter(self):
    print("Choose your starting Pokemon!")
    print("1. Bulbasaur")
    print("2. Charmander")
    print("3. Squirtle")

    starters = {"1": "bulbasaur", "2": "charmander", "3": "squirtle"}

    while True:
      choice = input("Enter your choice (1-3): ")
      if choice in starters:
        data = get_pokemon_data(starters[choice])
        if data:
          starter = Pokemon(**data)
          self.add_pokemon(starter)
          print(f"You chose {starters[choice]}! Great choice!")
          return
      print("Invalid choice, try again.")
  
  def main_game_loop(self):
    '''Main game loop menu'''
    game = Pokemon("GameHelper", 0, 0, 0, None, "None") # Pokemon instance for use in methods
    while True:
      print('''
============== Menu ================
1.) Search for a Pokemon
2.) View our team
3.) Remove Pokemon from team
4.) Quit game
''')
      choice = int(input("(1-4): "))
      if choice == 1:
        game.go_hunting(self) #Go look for pokemon to catch
      elif choice == 2:
        self.show_collection() #View all the pokemon in the player's team
      elif choice == 3:
        game.remove_pokemon_menu(self)
      elif choice == 4:
        print("Thanks for playing!")
        break
      else:
         print("Invalid choice.")
      
if __name__ == "__main__":
    name = input("Enter your trainer name: ")
    if not name:
        name = "Ash"
    player = Player(name)
    player.choose_starter()
    player.main_game_loop()