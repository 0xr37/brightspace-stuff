# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Mystery Adventure Game - Week 2 Lab Solution
# Encapsulation and Data Handling in Mystery Adventure Game
#
# Learning objectives of lab week 2:
# 1. Encapsulation:
#    - The lab demonstrates the concept of encapsulation by creating a class
#      hierarchy (CrimeScene)
#      that encapsulates related data (location, clues, investigation status)
#      and behaviors (methods).
#    - Encapsulation is achieved by using access control mechanisms to protect
#      the internal state of the class (__ prefix), preventing direct
#      modification of attributes and methods from external code.
# 2. Data Handling and Access Control:
#    - The lab teaches how to control access to class attributes and methods by
#      implementing access control mechanisms (private/protected attributes,
#      public methods).
#    - Students apply getter and setter methods via the decorator notation in
#      Python to provide controlled access to private attributes.
# 3. Creating Structured Class Hierarchies:
#    - The lab introduces the creation of a structured class hierarchy with the
#      CrimeScene class.
#    - Students learn how to create classes that encapsulate specific data and
#      methods related to a particular aspect of the game.
# 4. Object Interaction and Collaboration:
#    - The Game class interacts with the CrimeScene object by invoking its
#      methods (investigate_crime_scene).
#    - Students understand how objects collaborate and communicate within a
#      larger system.
# 5. Practical Application of OOP Concepts:
#    - The lab reinforces the application of OOP concepts by providing a
#      tangible scenario (crime scene investigation) where encapsulation and
#      data handling are crucial for
#      maintaining a well-structured and organized codebase.
# 6. Accessors and Mutators:
#    - Students learn the significance of getter and setter methods in
#      accessing and modifying private attributes.
#    - They grasp the importance of controlled access to data for maintaining
#      the integrity of the class's internal state.
# 7. Encapsulation Benefits:
#    - Through the lab exercise, students understand the benefits of
#      encapsulation in creating modular, reusable, and maintainable code.
#    - They witness how encapsulation minimizes the risk of unintended side
#      effects due to direct manipulation of attributes.
# 8. Abstraction and Modularity:
#    - Students apply abstraction by interacting with the CrimeScene class's
#      methods without needing to know the internal implementation details.
#    - The lab promotes modularity by separating different aspects of the game
#      into distinct classes.

class CrimeScene:
    """The CrimeScene class contains crime scene details such as
    location, clues, and investigation status."""

    def __init__(self, location):
        self.location = location
        self.__clues = []
        self.__investigated = False

    # the property decorator is used to define getter and setter methods for
    # the location and investigated attributes
    # within the CrimeScene class. This notation enhances encapsulation by
    # providing controlled access to the
    # attributes while maintaining a more concise and readable code structure.
    @property
    def investigated(self):
        return self.__investigated

    @investigated.setter
    def investigated(self, value):
        if isinstance(value, bool):
            self.__investigated = value
        else:
            print("investigated is expected to be a boolean.")

    def add_clue(self, clue):
        """This method adds clues to the crime scene investigation."""
        self.__clues.append(clue)

    def review_clues(self):
        """At the moment there are no checks on who can see the clues. We
        might need some further protection here."""
        return self.__clues


class Game:
    """The Game class interacts with the CrimeScene object to simulate crime
    scene investigation. The investigate_crime_scene method within the Game
    class invokes the investigate method of the CrimeScene class to set the
    investigation status."""

    def __init__(self):
        self.running = True
        self.game_started = False
        self.crime_scene = CrimeScene("Mansion's Drawing Room")

    def run(self):
        print("Welcome to 'The Poirot Mystery'")
        print("You are about to embark on a thrilling adventure as a "
              "detective.")
        print("Your expertise is needed to solve a complex case and unveil "
              "the truth.")

        while self.running:
            self.update()

    def update(self):
        if not self.game_started:
            player_input = input("Press 'q' to quit or 's' to start: ")
            if player_input.lower() == "q":
                self.running = False
            elif player_input.lower() == "s":
                self.game_started = True
                self.start_game()
        else:
            if not self.crime_scene.investigated:
                player_input = input("Press 'q' to quit, 'c' to continue, "
                                     "'i' to investigate the crime scene or "
                                     "'r' to review your clues. ")
            else:
                player_input = input("Press 'q' to quit, 'c' to continue "
                                     "'r' to review your clues. ")

            if player_input.lower() == "q":
                self.running = False
            elif player_input.lower() == "c":
                self.continue_game()
            elif (player_input.lower() == "i" and not
            self.crime_scene.investigated):
                self.investigate_crime_scene()
            elif player_input.lower() == "i" and self.crime_scene.investigated:
                print("You've already investigated the crime scene.")
            elif (player_input.lower() == 'r' and not
            self.crime_scene.review_clues()):
                print("You haven't found any clues yet.")
            elif player_input.lower() == 'r' and self.crime_scene.review_clues():
                print("Your clues so far: ")
                print(self.crime_scene.review_clues())

    def start_game(self):
        player_name = input("Enter your detective's name: ")
        print(f"Welcome, Detective {player_name}!")
        print("You find yourself in the opulent drawing room of a grand "
              "mansion.")
        print("As the famous detective, you're here to solve the mysterious "
              "case of...")
        print("'The Missing Diamond Necklace'.")
        print("Put your detective skills to the test and unveil the truth!")

        # Enhanced introduction: Player chooses a door to investigate
        door_choice = input("You notice two doors in the room. Enter '1' to "
                            "investigate the left door, '2' for the right "
                            "door: ")
        if door_choice == "1":
            print("As you approach the left door, you hear a faint "
                  "whisper... The plot thickens!")
            self.crime_scene.add_clue("faint whisper")
        elif door_choice == "2":
            print("You open the right door to reveal a hidden passage... "
                  "What secrets does it hold?")
            self.crime_scene.add_clue("hidden passage behind door 2")
        else:
            print("You hesitate, not sure which door to investigate first...")

    def investigate_crime_scene(self):
        print("You step into the dimly lit crime scene. Broken glass lies "
              "near the window, and a table is overturned.")
        self.crime_scene.add_clue("broken glass near window")
        self.crime_scene.add_clue("an overturned table at crime scene")
        print("There's a distinct smell of perfume lingering in the air. "
              "The mystery deepens.")
        self.crime_scene.add_clue("smell of perfume")
        self.crime_scene.investigated = True

    def continue_game(self):
        print("You continue your investigation, determined to solve the "
              "mystery...")


if __name__ == "__main__":
    game = Game()
    game.run()
