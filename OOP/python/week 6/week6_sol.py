# CMPU 2016 Object-Oriented Programming
# TU857-2
# 2024-25, Semester 1: Python with Sunder Ali Khowaja
# SunderAli.Khowaja@tudublin.ie
#
# Mystery Adventure Game - Week 6 Lab Solution
# Magic Methods and Operator Overloading
#
# Learning objectives lab week 5:
# 1. Magic Methods Understanding:
#   - Comprehend the concept of magic methods in Python and their role in
#   customizing object behavior.
#   - Recognize that magic methods are invoked by built-in functions and
#   operators.
# 2. Operator Overloading and Interaction:
#   - Understand the concept of operator overloading and its importance in
#   allowing user-defined classes to work with built-in operators.
#   - Learn how to define custom behavior for various operators through
#   magic methods.
# 3. Implementing Magic Methods:
#   - Gain practical experience in implementing common magic methods such
#   as __str__, __repr__, __eq__, and __lt__.
#   - Understand the purpose of each magic method and its impact on object
#   interactions and representations.
# 4. Customizing Object Behavior:
#   - Learn to use magic methods to customize object behavior in meaningful
#   ways, improving user experience and code readability.
#   - Apply magic methods to provide well-defined string representations,
#   equality checks, and ordering comparisons
#     for your classes.
# 5. Operator Overloading in Practice:
#   - Understand how to define and use overloaded operators such as +, ==,
#   and < for your custom classes.
#   - Explore the potential of operator overloading to enhance the
#   expressive power of your code.
# 6. Application of Advanced Concepts:
#   - Apply magic methods and operator overloading to an existing codebase,
#   showcasing how they can improve the functionality and interactions of
#   your program.
#   - Gain confidence in using these advanced features to extend your class
#   hierarchies.
# 7. Challenge Task Engagement (optional):
#   - Engage in the challenge task to create a custom magic method that
#   calculates a score based on interactions, demonstrating creativity and
#   critical thinking.

from abc import ABC, abstractmethod


class CrimeScene:
    # This class has not changed in this lab.
    def __init__(self, location):
        self._location = location
        self._clues = []
        self._investigated = False

    @property
    def location(self):
        return self._location

    def add_clue(self, clue):
        self._clues.append(clue)

    @property
    def investigated(self):
        return self._investigated

    @investigated.setter
    def investigated(self, value):
        self._investigated = value


class Character(ABC):  # Make Character an abstract class
    """In this solution, the Character class has been enhanced with several
    magic methods and operator overloads:
    __str__: This method provides a human-readable string representation
    of the character object.
    __eq__: This method defines the equality comparison between character
    objects.
    __lt__: This method defines the less-than comparison between character
    objects.

    The Suspect and Witness classes have also been enhanced with their
    respective magic methods and operator overloads:

    __repr__: This method provides a string representation that can be used
    to recreate the object.
    __add__: This method defines the behavior of the + operator between
    witness objects, combining their
    observations. """

    def __init__(self, name, dialogue):
        # Even in abstract classes we see encapsulation  as before.
        self._name = name
        self._dialogue = dialogue
        self._interacted = False

    def __str__(self):
        return f"{self.__class__.__name__}: {self._name}"

    def __eq__(self, other):
        if isinstance(other, Character):
            return self._name == other._name
        return False

    def __lt__(self, other):
        if isinstance(other, Character):
            return len(self._name) < len(other._name)
        return False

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

class NPC(Character):
    """
    A class that implements the abstract class Character.
    The perform_action method must provide logic.
    The purpose of this class is to provide characters that are not
    essential for the mystery.
    """

    def perform_action(self):
        return f"{self._name} decides to hang around and see what will happen."

    def interact(self):
        interaction = super().interact()
        return interaction + "\nI know nothing!"

class Suspect(Character):
    """
    This class is derived from Character, which is an abstract parent class.
    The method perform_action is required to be implemented from the
    abstract class.
    This lab includes a new magic method.
    """
    def __init__(self, name, dialogue, alibi):
        super().__init__(name, dialogue)
        self._alibi = alibi

    def __repr__(self):
        """
        Magic Method to handle the representation of a class.
        This method is used to define the "formal" or "developer-friendly"
        string representation of an object.
        It's intended to provide detailed information about the object for
        debugging and development purposes.
        It's often used by developers when they interact with objects,
        like in the Python shell.
        If __str__ is not defined, Python will fall back to using __repr__
        for the string representation of an object.
        :return: A string with information about the object.
        """
        return f"Suspect('{self._name}', '{self._dialogue}', '{self._alibi}')"

    def provide_alibi(self):
        """
        A method that prints a character's name and an alibi to screen.
        :return: None.
        """
        print(f"{self._name}'s Alibi: {self._alibi}")

    def perform_action(self):  # Implement the abstract method for Suspect
        """
        The implemented version of the abstract method in the parent class.
        It prints action information on this Suspect class.
        :return: None.
        """
        print(f"Suspect {self._name} nervously shifts and avoids eye contact.")

    def interact(self):
        interaction = super().interact()
        return interaction + "\nAm I a suspect?"


class Witness(Character):
    """
    This class is derived from Character, which is an abstract parent class.
    The method perform_action is required to be implemented from the
    abstract class.
    This lab includes a new magic method.
    """

    def __init__(self, name, dialogue, observation):
        super().__init__(name, dialogue)
        self._observation = observation

    def __add__(self, other):
        """
        One of the magic methods to be implemented. It controls what happens if
        two objects of this type are connected using the + operator.
        In this case observations are being added together.
        :param other: An object of the Witness class.
        :return: returns a Witness class.
        """
        if isinstance(other, Witness):
            combined_observation = f"{self._observation} and {other._observation}"
            combined_name = f"{self._name} and {other._name}"
            return Witness(combined_name, "Combined observations",
                           combined_observation)

    def share_observation(self):
        """
        A method specific to the Witness class.
        It prints the name of the Witness and his or her observation to
        screen.
        :return: None.
        """
        print(f"{self._name}'s Observation: {self._observation}")

    def perform_action(self):  # Implement the abstract method for Witness
        """
        The previously abstract method from the parent class, here with
        implementation logic. It prints the name of the Witness and some
        action text.
        :return: None.
        """
        print(f"Witness {self._name} speaks hurriedly and glances around "
              f"anxiously.")

    def interact(self):
        interaction = super().interact()
        return interaction + "\nI am a witness!"


class Game:
    def __init__(self):
        self.running = True
        self.game_started = False
        self.characters_interacted = False  # needed so that characters won't
        # be repeatedly called.

        self.crime_scene = CrimeScene("Mansion's Drawing Room")
        self.suspect = Suspect("Mr. Smith", "I was in the library all "
                                            "evening.", "Confirmed by the butler.")
        self.witness = Witness("Ms. Parker", "I saw someone near the window "
                                             "at the time of the incident.",
                               "Suspicious figure in dark clothing.")

        self.doors = ["Front door", "Library door", "Kitchen door"]
        self.doors_checker = [False, False, False] # avoid using a door again
        self.clues = [] # collecting all the clues


    def run(self):
        print("Welcome to 'The Poirot Mystery'")
        print("You are about to embark on a thrilling adventure as a detective.")
        print("Your expertise is needed to solve a complex case and unveil the truth.")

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
            player_input = input(
                "Press 'q' to quit, 'c' to continue, 'i' to interact, "
                "'e' to examine clues, or 'd' to choose a door: ")
            if player_input.lower() == "q":
                self.running = False
            elif player_input.lower() == "c":
                self.continue_game()
            elif player_input.lower() == "i":
                self.interact_with_characters()
            elif player_input.lower() == "e":
                self.examine_clues()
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
        ncp = int(input("If you want to speak to the witness and a suspect, "
                    "choose 1. \nIf you'd like to speak to other people in "
                        "the "
                    "room, choose 2: "))

        if ncp == 1:
            if not self.characters_interacted:
                print(
                    "You decide to interact with the witness and suspect in "
                    "the room:")
                clue_suspect = self.suspect.interact()
                self.crime_scene.add_clue(clue_suspect)
                print(clue_suspect)  # keep the outputs going

                suspect_alibi = self.suspect.provide_alibi()
                self.crime_scene.add_clue(suspect_alibi)
                print(suspect_alibi)

                # use the new abstract method
                print(self.suspect.perform_action())

                clue_witness = self.witness.interact()
                self.crime_scene.add_clue(clue_witness)
                print(clue_witness)

                witness_observation = self.witness.share_observation()
                self.crime_scene.add_clue(witness_observation)
                print(witness_observation)

                # use the new abstract method
                print(self.witness.perform_action())

                self.characters_interacted = True
            else:
                print(
                    "You have already interacted with the characters. They no "
                    "longer wish to speak to you.")
        elif ncp == 2:
            # Creating and interacting with characters
            print("You decide to speak to other people in the room:")
            indifferent_npc = NPC("Beatrice", "How do you do.")
            friendly_npc = NPC("Seamus", "Welcome to our village.")
            hostile_npc = NPC("Evil Goblin", "Leave this place!")

            characters = [indifferent_npc, friendly_npc, hostile_npc]

            for character in characters:
                print(character.interact())
                print(character.perform_action())

            self.crime_scene.add_clue("Three people are hanging around the "
                                      "scene who have nothing to do with the "
                                      "crime.")
        else:
            print("This was not an option.")

    def examine_clues(self):
        print("You decide to examine the clues at the crime scene.")
        if not self.crime_scene.investigated:
            print("You find a torn piece of fabric near the window.")
            self.crime_scene.add_clue("Torn fabric")
            self.crime_scene.investigated = True
        else:
            print("You've already examined the crime scene clues.")

    def choose_door(self):
        print("You decide to choose a door to investigate:")

        # nice output to show which door leads to what.
        # human friendly output starts with 1, default would be 0.
        for i, door in enumerate(self.doors, start=1):
            print(f"{i}. {door}")

        door_choice = int(input("Enter the number of the door you want to "
                             "investigate: "))

        if 0 < door_choice < len(self.doors)+1: # for valid entry check
            if door_choice == 1:
                if not self.doors_checker[0]:
                    print("As you approach the front door, you hear a faint "
                          "whisper... The plot thickens!")
                    self.crime_scene.add_clue("faint whisper near kitchen")
                    self.doors_checker[0] = True
                else:
                    print("You have looked in the front door already.")
            elif door_choice == 2:
                if not self.doors_checker[1]:
                    print("You open the library door to reveal a hidden "
                          "passage... "
                          "What secrets does it hold?")
                    self.crime_scene.add_clue("hidden passage behind library door")
                    self.doors_checker[1] = True
                else:
                    print("You've looked in the library already.")
            elif door_choice == 3:
                if not self.doors_checker[2]:
                    print("You open the kitchen door. The mansion's chef "
                          "prepares the evening meal. No clues to the mystery "
                          "can be unveiled.")
                    self.doors_checker[2] = True
                else:
                    print("You've looked in the kitchen already.")
        else:
            print("Invalid door choice.")


    def continue_game(self):
        print("You continue your investigation, determined to solve the mystery...")
        # Additional game content and interactions could go here


# Testing the Enhanced Game

if __name__ == "__main__":
    # The following code highlights how to use the magic methods and method
    # overloading
    # Creating character objects
    alice = Suspect("Alice", "I was at home.", "I have no alibi.")
    bob = Suspect("Bob", "I was at the park.", "I was with friends.")
    carol = Witness("Carol", "I saw someone running away.", "They had a hat.")
    dave = Witness("Dave", "I heard a loud noise.", "The noise came from the "
                                                    "East.")

    # Interacting with characters
    alice.interact()
    bob.interact()
    carol.interact()
    dave.interact()

    # Using magic methods and operator overloads
    print("\nMagic Methods and Operator Overloading Example:")
    print(alice)  # Calls __str__ method
    print(f"Are Alice and Bob the same person? {alice == bob}")
    print(f"Are Bob and Bob the same person? {bob == bob}")
    print(f"Is Bob before Carol? {bob < carol}")  # Calls __lt__ method
    combined_witness = carol + dave  # Calls __add__ method
    print(f"Who is the new Witness? {combined_witness}")
    combined_witness.share_observation()

    # game = Game()
    # game.run()
