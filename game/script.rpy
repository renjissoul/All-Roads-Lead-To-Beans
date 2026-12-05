define y = Character(" ", image="you")
define u = Character(None, what_xalign=0.5)
define r = Character("Rat King", image="rat")

image beans_dream = Movie(play="cutscenes/beans.webm", size=(640, 360), loop=True)
image sleeping = Movie(play="cutscenes/sleeping.webm", size=(1440, 1080), loop=True)
image dream = Solid("#FAF9FE")
image awake = ("images/awake.png")
image storefront = ("images/storefront.png")    
image store = ("images/store.png")
image store_puddle = ("images/store puddle.png")
image beans_obtained = "images/beans obtained.png"
image white = Solid("#ffffff")
image black = Solid("#000000")
image beans_shelf = "images/beans shelf.png"
image walk_past_puddle = "images/walk past puddle.png"
image fixing_tie = "images/fixing tie.png"
image check_phone = "images/checking phone.png"
image no_beans = Movie(play="images/horror.webm", size=(1440, 1080), loop=True)

image rat default = "images/rat default.png"
image rat happy = "images/rat sprite happy.png"
image rat evil = "images/rat ominous.png"
image side you = ("images/side you default.png")
image side you thinking = "images/side you thinking.png"
image side you shocked = "images/side you shocked.png"
image side you concerned = "images/side you concerned.png"
image side you suspicious = "images/side you suspicious.png"
image side you happy = "images/side you happy.png"
image side rat king default = "images/side rat default.png"
image side rat king evil = "images/side rat evil.png"
image side rat king happy = "images/side rat happy.png"

image alleyway_front = "images/alleyway front.png"
image inneralley = "images/inner_alley.png"
image alley_wall = "images/alleyway wall.png"
image pizza = "images/pizza obtained.png"
image beans = "images/beans.png"
transform halfsize():
    zoom 0.5
default persistent.car_death = False
default persistent.pizza_death = False
default persistent.banana_death = False
default persistent.completedgame = False
default persistent.phone_death = False
default persistent.ending_points = 0

label start:
    scene dream with dissolve
    play music "lullaby.mp3"
    play sound "snoring.mp3"
    show beans_dream at truecenter
    $ renpy.pause(5.0, hard=True) 
    hide beans_dream with fade
    stop sound
    stop music fadeout 1.0

    $ renpy.movie_cutscene("cutscenes/wakeup.webm")
    scene awake with dissolve
    if persistent.completedgame:
        jump next_morning

    elif persistent.ending_points >2:
        y concerned "This feels strangely familiar."

    elif persistent.ending_points >1:
        y concerned "I swear I've had this dream before." 
        y "Maybe I just really want some baked beans."

    elif persistent.ending_points >0:
        y thinking "You ever get a feeling of deja vu?"

    y "..."
    y default "I'm hungry."
    y thinking "Maybe I should call in sick and go to the shops instead..."
    u "Overworked, you had fallen asleep in your work attire the night prior."
    u "You are in no shape to attend another shift."
    u "And so, you pick up your keys and begin your journey on foot."

    scene storefront with dissolve
    u "Cars are speeding from both directions."
    y "I need to cross the road to get to the store..."
    menu:
        "Cross the road":
            u "You take a few steps forward, your mouth already watering at the thought of beans."
            y shocked "-!!" with vpunch
            call car_death from _call_car_death

        "Look both ways" if persistent.car_death:
            u "You cross the road with little effort, reaching the storefront."
            u "Your stomach growls at the thought of baked beans."
            u "Suddenly, a noise from the alleyway to your right catches your attention."
            scene alleyway_front
            u "\"Squeak! Squeak!\""
            y thinking "Huh? What's that?"
            menu:
                "Check out the noise":
                    u "The noises have distracted you from your hunger."
                    u "Curious, you walk closer to the alleyway."
                    y suspicious "It's a bit sketchy... but I suppose I'll check it out."
                    scene inneralley with dissolve
                    u "\"Squeak! Squeak!\""
                    y scared side "What is that?..."
                    scene alley_wall with dissolve
                    show rat at halfsize, center with dissolve
                    r default "Hello."
                    y scared down "A rat??!"
                    r "I am the Rat King."
                    r "I want something of yours."
                    u "The talking creature stares at something above your head. {w=0.5}Or rather, something on it."
                    r evil "I have come to make an offer."
                    r "I shall give you something you need in return."
                    y suspicious "???"
               
                    menu:
                        "Give the Rat King your strand of hair":
                            r happy "I give you my gratitude."
                            r happy "Here, as promised."      
                            window hide  
                            scene black with dissolve
                            show pizza with dissolve  
                            y thinking "A pizza?..."
                            u "Your stomach growls."
                            menu:
                                "Eat the pizza.":
                                    call pizza_death from _call_pizza_death
                                    jump start

                "Ignore the noise":
                    u "Your hunger pulls your mind back to the storefront."
                    u "There's nothing more you want than those baked beans." 
                    play audio "storebell.mp3" volume 1.0
                    scene store with dissolve
                    y "..."
                    y "I don't think anyone's here."
                    u "Walking towards the aisles, you notice a puddle at your feet."
                    scene store_puddle with dissolve
                    menu:
                        "Walk around the puddle.":
                            jump banana_death

                        "Walk through the puddle":
                            jump banana_death


    return

label car_death:
    scene black with dissolve
    play audio ["<silence 1.0>", "car crash.mp3"]
    $ renpy.movie_cutscene("cutscenes/car death.webm")
    centered "{color=#ffffff}{size=40}There are no baked beans in the afterlife.{/size}{/color}"
    centered "{color=#ffffff}{size=40}You can't die yet. {w=0.5}Not without your beans. \n{w=0.5}You'll just have to try again..."
    $ renpy.movie_cutscene("cutscenes/death.webm")
    $ persistent.car_death = True    
    $ persistent.ending_points +=1
    jump start

label pizza_death:
    u "Forgetting all about the beans, you shove the slice in your mouth."
    y happy "{i}Nom.. nom nom...{/i}"
    y shocked "-!!" with vpunch
    hide pizza
    play audio ["<silence 2.5>", "grunt.mp3"]
    $ renpy.movie_cutscene("cutscenes/pizza_death.webm")
    scene black with dissolve
    centered "{color=#ffffff}{size=40}Rats don't wash their hands.{/size}{/color}"
    centered "{color=#ffffff}{size=40}You should've just gotten the beans... {w=0.5}Bounce back and try again.{/size}{/color}"
    $ renpy.movie_cutscene("cutscenes/death.webm")
    $ persistent.pizza_death = True
    $ persistent.ending_points +=1
    jump start
                        
label banana_death:
    scene walk_past_puddle
    u "You successfully avoid slipping on the puddle."
    u "Finally, you make your way to the canned food aisle."
    scene black

    if persistent.banana_death:
        jump good_ending
    
    else:
        u "Suddenly, you feel something underneath your foot."
        y shocked "-!!" with vpunch
        $ renpy.movie_cutscene("cutscenes/banana_death.webm")
        centered "{color=#ffffff}{size=40}Did you think the puddle would be the end of it?{/size}{/color}"
        centered "{color=#ffffff}{size=40}Looks like you'll have to try again.{/size}{/color}"
        $ renpy.movie_cutscene("cutscenes/death.webm")
        $ persistent.banana_death = True
        $ persistent.ending_points +=1
        jump start

label good_ending:
    centered "{color=#ffffff}{size=40}You finally see it.{/size}{/color}"
    scene white with fade
    play music "sparkle.mp3"
    scene beans_shelf with dissolve
    $ renpy.pause(3.0, hard=True)
    scene beans_obtained with dissolve
    $ renpy.pause(3.0, hard=True)
    stop music fadeout 1.0
    scene black with dissolve
    centered "{color=#ffffff}{size=40}At last... {w=0.5}You get your beans.{/size}{/color}" 
    $ renpy.movie_cutscene("cutscenes/eating.webm")
    centered "{color=#ffffff}{size=40}Your hunger is satisfied. {w=0.5}For now...{/size}{/color}"
    scene white with dissolve
    play sound "snoring.mp3"
    show sleeping with dissolve
    $ renpy.pause(5.0, hard=True)
    stop sound fadeout 1.0
    scene black with fade
    $ persistent.completedgame = True
    centered "{color=#ffffff}{size=40}{i}CHAPTER 2: A NEW DAY{/i}{/size}{/color}"
    return

label next_morning:
    scene awake with dissolve
    if persistent.phone_death:
        y "The same dream..."
    scene fixing_tie with fade
    y default "Looks like I'll have to go in today."
    y thinking "Should I call in sick again?..."
    y concerned "It's probably best I don't to avoid disciplinary action."
    u "Your stomach growls."
    y thinking "But the beans..."
    play sound "phone vibration.mp3"
    u "\"Bzzt- Bzzt-\"" with vpunch
    u "Your phone vibrates on your desk multiple times."
    stop sound

    menu:
        "Check your phone.":
            scene check_phone with dissolve
            u "Countless notifications flood your screen, causing the device to lag."
            y concerned "99+ new notifications from work?!!"
            u "You begin to feel warmth emanating from the phone."
            y shocked "-!!" with vpunch
            scene black with fade
            $ renpy.movie_cutscene("cutscenes/phone_death.webm")
            scene black with fade
            centered "{color=#ffffff}{size=40}You probably should've have muted your work chat.{/size}{/color}"
            centered "{color=#ffffff}{size=40}Too bad, you'll just have to try again.{/size}{/color}"
            $ renpy.movie_cutscene("cutscenes/death.webm")
            $ persistent.phone_death = True
            $ persistent.ending_points +=1
            jump start



        "Leave the house." if persistent.phone_death:
            y default "I'm sure it's no big deal. I'll just tell them I had a debilitating illness for a few days."
            u "With hunger occupying your mind, you decide to neglect your responsibilites and head to the store."
            scene storefront with dissolve
            scene black with fade
            centered "{color=#ffffff}{size=40}You leave the house and cross the road like usual, \n{w=0.5}only to realise...{/size}{/color}"
            play sound "suspense.mp3"
            scene no_beans with fade
            $ renpy.pause(4.0, hard=True)
            scene black with fade


            centered "{color=#910005}{size=40}The store is closed.{/size}{/color}"
            centered "{color=#ffffff}{size=60}{i}TO BE CONTINUED...{/i}{/size}{/color}"
return

label splashscreen:
    scene black
    $ renpy.pause(1.0, hard=True)
    show text "{color=#ffffff}{size=40}This game contains loud noises, flashing images and depictions of violence.{/size}{/color}" with dissolve
    $ renpy.pause(3.0, hard=True)
    show text "{color=#ffffff}{size=40}Viewer discretion is advised.{/size}{/color}" with fade
    $ renpy.pause(2.0, hard=True)
    show text "{color=#ffffff}{size=40}Presented by the Bean Team...{/size}{/color}" with fade
    $ renpy.pause(2.0, hard=True)

    hide text with dissolve
    $ renpy.pause(1.0, hard=True)
    return
    





