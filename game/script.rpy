define e = Character("Eileen")
define mc = Character(_("MC"), color="#9393c2")

default ask_triggers = True
default persistent.playSplashscreen = None

init:
    $ persistent.playSplashscreen = True
    


# The game starts here

label splashscreen:
    if persistent.playSplashscreen == True:
        call trigger_warnings
        $ persistent.playSplashscreen = False
return


label start:
    if persistent.main_complete == False:
        call pt1_main

    elif persistent.main_complete == True:
        pass


return

