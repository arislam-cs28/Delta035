# default player_name = "Mori" # ERROR: AFTER DEFINING NAME HERE, NO OTHER NAME WORKS

define mc = Character(_("[player_name]"), color="#9393c2")

default persistent.playSplashscreen = None
default persistent.main_complete = False


init:
    $ persistent.playSplashscreen = True
    

# The game starts here

label splashscreen:
    if persistent.playSplashscreen == True:
        call trigger_warnings
        $ persistent.playSplashscreen = False
return

label start:
    $ player_name = renpy.call_screen("name", "What is your name, player?")
    $ player_name = player_name.strip()
    if not player_name:
        $ player_name = "Miriya"
    
    if not persistent.main_complete:

        $ player_name = renpy.call_screen("name", "What is your name, player?")
        $ player_name = player_name.strip()
        if not player_name:
            $ player_name = "Miriya"
        
        call pt1_main

        # $ persistent.main_complete = True

        return

    elif persistent.main_complete:
        call pt1_main
        return
        
return

