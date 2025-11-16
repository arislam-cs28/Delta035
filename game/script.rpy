# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")
define mc = Character(_("MC"), color="#9393c2")

default ask_triggers = True


# The game starts here.

label start:

    default persistent.main_complete = False

    call screen confirm("This game contains material that may be distressing to come players.\n Do you still wish to proceed?", Start(), Quit())

    if persistent.main_complete == False:
        call pt1_main

    elif persistent.main_complete == True:
        pass

    return
