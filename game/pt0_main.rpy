label pt0_main:
    # scene window_focused
    play music "audio/dark_01.mp3" volume 0.5
    # play beeping_segment
    # DELETE ANY LONG COMMENTS WHEN YOU ACTUALLY ADD THE BACKGROUNDS, SOUND EFFECTS, ETC

    # lighting flashes in a window which is seen from the pov of a person 
    # laying on a hospital bed (hospital bed is unfocused, window is in focus)
    "Why isn't the sky white even when it snows?"
    # mom liked to ask why god didn't respond even as his children were dying
    "It's blue, instead... The blue is sinkin' into the fluffy white."
    "The ground outside looks like it's covered by a pile of blankets. I wanna swim in it."
    "Papa said the snow's real soft. And cold."

    # doctor tells te person (whis is delta001) to shut their eyes, so there is blackout, 
    u_doc "Alright, kiddo, time to close your eyes, yeah?"
    u_mc "M'kay."

    # scene blackout with fade
    # and then the narrator feels a strong smell fill their senses.
    "Mama and Papa said they'd let me and Eli have a snowball fight if I was good to the doctor."
    "That's okay, 'cause I like the doctor. He's nice. He gave me a white blanket."
    "He doesn't usually do that. But I think he wants me to be warm."
    "But it's still cold."

    u_doc "You're going to start smelling something soon. Tell me when you do."
    u_mc "Mhm... now. Smell it now."
    "Strong, like cleanin' detergent."
    u_doc "Yeah? That's good. We'll start in 10, okay?"
    u_doc "You just sit back and rest. We'll wake you up when it's over."
    u_mc "M'kay..."

    "I feel dizzy. And sleepy. Detergent smells like sick people and clothes and the oil Mama likes... and..."
    "I want... to play. In the snow..."
    "And sleep..."

    # plain black screen for 1 second, before the mc falls
    
    # doctor says “patient is asleep. stable conditions.” we see the white outline of a glitching heart 
    # beating over and over again. in the background, doctors speak about the body with clinical jargon. 

    u_doc "{i}Come in and tell me the patient's conditions.{/i}"
    u_od "{i}He's asleep and in stable conditions. Heart's going at 65 BPM. Prepared for operation.{/i}"
    u_doc "{i}Thank you. Clean his body and hand me the scalpel.{/i}"
    u_od "{i}Of course, doc. We'll get right on it. Will only take 5.{/i}"

    "Where am I?"
    "It... hurts..."

    # flash of a body on a table before going black again <maybe like a small animation>
    
    u_doc "{i}Incision's been made. Is Nolan's heart beating properly?{/i}"
    u_od "{i}Perfectly stable. As is the patient. We're ready for transfer.{/i}"

    "I wanna go home."
    "Home?"
    "What's that?"

    # flash of a body on a table before going black again <maybe like a small animation>
    u_doc "{i}Done. Clean up the wound, please.{/i}"
    u_od "{i}Of course, doc.{/i}"
    u_doc "{i}I'll call over the others while we wait for the patient to awaken.{/i}"
    u_od "{i}Wait. Are you— you sure we're successful?{/i}"
    u_doc "{i}...We have to be, no?{/i}"
    u_od "{i}Yeah.{/i}"


    "I'm scared."
    "It's so dark..."
    jump pt0_two



label pt0_two:
    scene placeholder
    # blackout
    # then the screen blacks out once more and we see the outline of the body of a child in white, 
    # then eyes opening and suddenly its no longer black and white outline. 
    # the black and white flashes, inverting, before coming up as color for good when delta opens his eyes.
    # delta has dilated pupils here

    "And so bright, now."
    "So bright."

    # background switch to the ceiling lights, and the snow-covered window in periphery

    "What's that sound? Where am I?"
    "Oh, the doctor's. That's where I'm at. That's..."

    u_od "Holy f— Doc! He's awake! The kid's awake! Bring over the other one, doc!"
    u_em "I'm already here. No need to get him to call me."
    u_doc "Good, Em. The patient's awake. And quite resolute."
    u_od "Doc, he's—!"

    # background is still of the ceiling lights flickering, but with two pairs of hands hovering over delta

    "People're talkin' about me. But why? I don't know why, I'm scared, I—"

    u_doc "Lower your voice. His heartbeat's fluctuating too much."
    u_doc "Don't worry, kiddo. No need to be afraid."
    u_mc "M...kay...?"

    "The ceiling is three feet high. Sixteen. Sixteen. The man in the white suit. Doctor. The doctor's sixteen inches from me. The other man's loud, real loud."
    "I can't breathe. Where am I?"

    u_od "Your heart is beating really fast. Breathe, slowly. Do you know who I am? Or The doctor? Or..."
    u_doc "Let's start simple: do you know your name?"

    u_mc "...N-no."

    u_doc "I see. Well, your name is..."

    "The other other man — the not-doctor man — finishes."

    # show the sign being helf up by hands, and these dark-lashed eyes peeking form behing them

    u_em "...001. Our miracle of change. One of a kind, you are."
    u_em "Welcome to the world, 001."

    # delta's eyes stare up at the screen, wide and clear and unblinking
    "I don't know that man. I don't know him. But his voice— It's soothin. I like it. I've heard it somewhere before."
    "But I can't remember where. Or when."
    "I wish I..."

    # show emory's eyes, soft and gentle upon seeing delta, his slightly confused furrow in the brows looking maddening
    "{i}...knew who he was.{/i}"
    "His hands are touching mine. They're warm. {i}He's warm.{/i} Real warm."

    u_em "Well then, I hope we get along well, 001."
    u_mc "...Yes. Get along."

    jump pt0_three

label pt0_three:
    # snow falls in a window, which is seen from the POV of Delta 001 laying in his hospital bed
    "The snow blanketin' the windows could've swallowed us whole. It's pretty."
    "And white, like notepads. What are notepads for? Memories. I'm forgetting soemthing? Am I? I dont know."
    "My heart feels weird."
    "But the snow still falls."
    "The snow still falls."
    stop music fadeout 1.0
    jump pt0_screen


label pt0_screen:
    # eventually replace this with the proper webm animation (defined in canva whiteboard)
    scene placeholder with fade 

    "Welcome to {i}Animus Astrum.{/i}"
    "Enjoy your stay!"


    return