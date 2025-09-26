# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Mystery Adventure Game - Week 5 Lab Solution
# Polymorphism and Abstract Classes
#
# Learning objectives lab week 5:
# 1. Polymorphism and its Role:
#    - Understand the concept of polymorphism and its significance in
#    object-oriented programming.
#    - Recognize how polymorphism allows objects of different classes to be
#    treated as objects of a common superclass.
#    - Comprehend how method overriding contributes to achieving polymorphic
#    behavior.
# 2. Abstract Classes and Methods:
#    - Learn the purpose of abstract classes in OOP and their role in
#    defining a common interface for subclasses.
#    - Understand how abstract methods provide a blueprint for behavior in
#    subclasses.
#    - Grasp the concept of abstract methods that have no implementation in
#    the superclass.
# 3. Implementing Abstract Structures:
#    - Gain experience in implementing abstract classes using the ABC
#    metaclass from the abc module.
#    - Understand the syntax and usage of the @abstractmethod decorator to
#    declare abstract methods.
#    - Learn how to provide concrete implementations of abstract methods in
#    subclasses.
# 4. Polymorphism in Action:
#    - Apply polymorphism to design and implement a more flexible and
#    extensible system.
#    - Observe how different subclasses with their own implementations of
#    abstract methods can be used interchangeably.
# 5. Enhancing Class Hierarchies:
#    - Recognize the benefits of abstract classes and polymorphism in
#    designing complex class hierarchies.
#    - Understand how abstract structures contribute to code modularity,
#    reusability, and maintainability.
#    - Learn how abstract classes can promote adherence to common standards
#    while allowing customization in subclasses.
# 6. Object Interaction and Method Invocation:
#    - Realize the impact of polymorphism on object interaction and method
#    invocation.
#    - Understand how dynamic method resolution allows the appropriate
#    overridden method to be invoked based on the actual object's type.
# 7. Applying Advanced Concepts:
#    - Gain proficiency in integrating advanced concepts like abstract
#    classes and polymorphism into an existing codebase.
#    - Practice making modifications to classes and methods to align with
#    the new abstract structure.
# 8. Challenge Task (optional):
#    - Apply creativity and problem-solving skills to extend the codebase by
#    introducing new character types and implementing their behaviors
#    through abstract methods.
#    - By completing this lab, you will have a solid grasp of how
#    polymorphism and abstract structures enhance the design, modularity,
#    and flexibility of object-oriented systems.
#    You will also gain experience in implementing abstract classes and
#    methods to create a more unified and robust class hierarchy.


from abc import ABC, abstractmethod

class CrimeScene:
    # This class has not changed in this lab.
    def __init__(self, location):
        self.location = location
        self.__clues = []
        self.__investigated = False

    @property
    def investigated(self):
        return self.__investigated

    @investigated.setter
    def investigated(self, value):
        self.__investigated = value

    def add_clue(self, clue):
        self.__clues.append(clue)

    def review_clues(self):
        """At the moment there are no checks on who can see the clues. We
        might need some further protection here."""
        return self.__clues




class Character(ABC):  # Make Character an abstract class
    """In this solution, the Character class has been transformed into an
    abstract class by using the ABC class.
    An abstract method named perform_action has been declared in the
    Character class. The Suspect and Witness subclasses then implement this
    abstract method with specific actions that demonstrate polymorphism. """

    def __init__(self, name, dialogue):
        # Even in abstract classes we see encapsulation  as before.
        self._name = name
        self._dialogue = dialogue
        self._interacted = False

    @abstractmethod  # Declares an abstract method using a decorator.
    def perform_action(self):
        pass  # Abstract methods never contain any actual logic. The
        # transfer statement "pass" allows for this.

    # An abstract class must contain at least one abstract method.
    # However, "normal" methods may also be contained.
    def interact(self):
        if not self._interacted:
            interaction = f"{self._name}: {self._dialogue}"
            self._interacted = True
        else:
            interaction = f"{self._name} is no longer interested in talking."

        return interaction


class Suspect(Character):
    def __init__(self, name, dialogue, alibi):
        super().__init__(name, dialogue)
        self._alibi = alibi

    def provide_alibi(self):
        return f"{self._name}'s Alibi: {self._alibi}"

    def perform_action(self):  # Implement the abstract method for Suspect
        return (f"Suspect {self._name} nervously shifts and avoids eye "
                f"contact.")

    def interact(self):
        interaction = super().interact()
        return interaction + '\nAm I a suspect?'

class Witness(Character):
    def __init__(self, name, dialogue, observation):
        super().__init__(name, dialogue)
        self._observation = observation

    def share_observation(self):
        return f"{self._name}'s Observation: {self._observation}"

    def perform_action(self):  # Implement the abstract method for Witness
        return (f"Witness {self._name} speaks hurriedly and glances around "
        "anxiously.")

    def interact(self):
        interaction = super().interact()
        return interaction + "\nI am a witness!"

# Concrete class implementing the abstract methods
class NPC(Character):
    def perform_action(self):
        return f"{self._name} decides to hang around and see what will happen."

    def interact(self):
        interaction = super().interact()
        return interaction + "\nI know nothing!"


class Game:
    def __init__(self):
        self.__running = True
        self.__game_started = False
        self.__characters_interacted = False # no double interactions
        self.__npcs_interacted = False # no double interactions

        self.__crime_scene = CrimeScene("Mansion's Drawing Room")
        self.__suspect = Suspect("Mr. Smith", "I was in the library all "
                                            "evening.", "Confirmed by the butler.")
        self.__witness = Witness("Ms. Parker", "I saw someone near the window "
                                             "at the time of the incident.",
                               "Suspicious figure in dark clothing.")
        self.__doors = ["Front door", "Library door", "Kitchen door"]
        self.__doors_checker = [False, False, False] # used to check if door
        # has
        # been checked
        self.__clues = []

    def run(self):
        print("Welcome to 'The Poirot Mystery'")
        print("You are about to embark on a thrilling adventure as a detective.")
        print("Your expertise is needed to solve a complex case and unveil the truth.")

        while self.__running:
            self.update()

    def update(self):
        if not self.__game_started:
            player_input = input("Press 'q' to quit or 's' to start: ")
            if player_input.lower() == "q":
                self.__running = False
            elif player_input.lower() == "s":
                self.__game_started = True
                self.start_game()
        else:
            player_input = input(
                "Press 'q' to quit, 'c' to continue, 'i' to interact, "
                "'e' to examine clues, 'r' to review clues, or 'd' to "
                "choose a door: ")
            if player_input.lower() == "q":
                self.__running = False
            elif player_input.lower() == "c":
                self.continue_game()
            elif player_input.lower() == "i":
                self.interact_with_characters()
            elif player_input.lower() == "e":
                self.examine_clues()
            elif player_input.lower() == "r":
                clues = self.__crime_scene.review_clues()
                if clues:
                    print(clues)
                else:
                    print("You have not found any clues yet.")
            elif player_input.lower() == "d":
                self.choose_door()

    def start_game(self):
        player_name = input("Enter your detective's name: ")
        print(f"Welcome, Detective {player_name}!")
        print("You find yourself in the opulent drawing room of a grand mansion.")
        print("As the famous detective, you're here to solve the mysterious case of...")
        print("'The Missing Diamond Necklace'.")
        print("Put your detective skills to the test and unveil the truth!")

    def interact_with_characters(self):
        """The interact_with_characters method within the Game class
        demonstrates the interaction with characters,
        where each character's dialogue and unique actions (e.g., providing
        an alibi, sharing an observation) are
        displayed. """

        # Polymorphic Behavior: When you call the interact_with_characters
        # method in the Game class, you are interacting with both the
        # Suspect and Witness objects. Despite the different underlying classes,
        # the method call remains consistent, thanks to polymorphism.  This
        # allows you to handle each character uniformly and call their
        # specialized behavior, demonstrating polymorphic behavior.

        print("You decide to interact with the characters in the room.")
        character = int(input("If you want to speak to the witness and a "
                           "suspect, "
                    "choose 1. \nIf you'd like to speak to other people in "
                        "the "
                    "room, choose 2: "))

        if character == 1:
            if not self.__characters_interacted:
                print(
                    "You decide to interact with the witness and suspect in "
                    "the room:")

                clue_suspect = self.__suspect.interact()
                self.__crime_scene.add_clue(clue_suspect)
                print(clue_suspect)  # keep the outputs going

                suspect_alibi = self.__suspect.provide_alibi()
                self.__crime_scene.add_clue(suspect_alibi)
                print(suspect_alibi)

                # use the new abstract method
                print(self.__suspect.perform_action())

                clue_witness = self.__witness.interact()
                self.__crime_scene.add_clue(clue_witness)
                print(clue_witness)

                witness_observation = self.__witness.share_observation()
                self.__crime_scene.add_clue(witness_observation)
                print(witness_observation)

                # use the new abstract method
                print(self.__witness.perform_action())

                self.__characters_interacted = True
            else:
                print(
                    "You have already interacted with the characters. They no "
                    "longer wish to speak to you.")
        elif character == 2:
            if not self.__npcs_interacted:
                # Creating and interacting with characters
                print("You decide to speak to other people in the room:")
                indifferent_npc = NPC("Beatrice", "How do you do.")
                friendly_npc = NPC("Seamus", "Welcome to our village.")
                hostile_npc = NPC("Evil Goblin", "Leave this place!")

                characters = [indifferent_npc, friendly_npc, hostile_npc]

                for character in characters:
                    print(character.interact())
                    print(character.perform_action())

                self.__crime_scene.add_clue(
                    "Three people are hanging around the "
                    "scene who have nothing to do with the "
                    "crime.")

                self.__npcs_interacted = True
            else:
                print("People in the room are tied of you. They no longer "
                      "want to speak to you.")
        else:
            print("This was not an option.")

    def examine_clues(self):
        print("You decide to examine the clues at the crime scene.")
        if not self.__crime_scene.investigated:
            print("You find a torn piece of fabric near the window.")
            self.__crime_scene.add_clue("Torn fabric")
            self.__crime_scene.investigated = True
        else:
            print("You've already examined the crime scene clues.")

    def choose_door(self):
        print("You decide to choose a door to investigate:")
        for i, door in enumerate(self.__doors, start=1):
            print(f"{i}. {door}")
        door_choice = int(input("Enter the number of the door you want to "
                             "investigate: "))

        if 0 < door_choice < len(self.__doors)+1: # for valid entry check
            # print(f"You enter the {self.doors[door_choice]}.")
            if door_choice == 1:
                if not self.__doors_checker[0]:
                    print("As you approach the front door, you hear a faint "
                          "whisper... The plot thickens!")
                    self.__crime_scene.add_clue("faint whisper near kitchen")
                    self.__doors_checker[0] = True
                else:
                    print("You have looked in the front door already.")
            elif door_choice == 2:
                if not self.__doors_checker[1]:
                    print("You open the library door to reveal a hidden "
                          "passage... "
                          "What secrets does it hold?")
                    self.__crime_scene.add_clue("hidden passage behind library door")
                    self.__doors_checker[1] = True
                else:
                    print("You've looked in the library already.")
            elif door_choice == 3:
                if not self.__doors_checker[2]:
                    print("You open the kitchen door. The mansion's chef "
                          "prepares the evening meal. No clues to the mystery "
                          "can be unveiled.")
                    self.__doors_checker[2] = True
                else:
                    print("You've looked in the kitchen already.")
        else:
            print("Invalid door choice.")


    def continue_game(self):
        print("You continue your investigation, determined to solve the mystery...")
        # Additional game content and interactions could go here

# Testing the Enhanced Game

if __name__ == "__main__":
    game = Game()
    game.run()
