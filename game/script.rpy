init:
    default persistent.playedSplashscreen = None
    default persistent.main_complete = False
    if not persistent.playedSplashscreen:
        $ persistent.playedSplashscreen = False
    
$ persistent.playedSplashscreen = False

# The game starts here

label splashscreen:
    if not persistent.playedSplashscreen:
        call trigger_warnings
        $ persistent.playedSplashscreen = True
    return

label start:
    ###############################################################################
    ## INITIAL / PRE-GAME SCREENS
    ###############################################################################    

    $ player_name = renpy.call_screen("name", "What is your name, player?")
    $ player_name = player_name.strip()
    if not player_name:
        $ player_name = "Adele"

    ###############################################################################    
    ## MAIN ROUTE - INITIAL DELTA-035 PATH
    ###############################################################################
    if not persistent.main_complete:
        
        $ part = 0
        call pt0_main

        $ part = 1
        call pt1_main 

        # $ part = 2
        # call pt2_main

        # $ part = 3
        # call pt3_main



        # $ persistent.main_complete = True

        return


    ###############################################################################    
    ## ALTERNATE ROUTEs - PASSED DELTA-035's PATH
    ###############################################################################
    elif persistent.main_complete:
        pass
        
return

