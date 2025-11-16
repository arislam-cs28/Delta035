# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")


# The game starts here.

label start:

    default persistent.timeline = 0
    $ persistent.timeline = 0

    default persistent.main_complete = false
    $ part = 0

    if persistent.main_complete = false:
        if persistent.timeline = 0:
        
        $ part = 1
        call pt1_main

        $ part = 2
        call pt2_main

        $ part = 3
        call pt3_main

    elif persistent.main_complete = true:


    return
