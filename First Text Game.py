def Choices():
    print("1. Option A")
    print("2. Option B")
    print("3. Option C")
    choice = input("Select an option (1-3): ")
    return choice

print("Welcome to a basic text based game, what would you like to do?  1. Save a princess, 2. Cause chaos, 3. Defeat Evil")
user_choice = Choices()
if user_choice == '1':
    print("There is a castle in front of you, the princess is at the top, what would you like to do!?  1. Run away. 2. Charge in bashfully! 3. Sneak in.")
    user_choice = Choices()
    if user_choice == '1':
        print("You chose to run away like a coward.  GAME OVER!")
    elif user_choice == '2':
        print("You chose to BASH your way in! You slam down the door, two more doors stand in front of you. 1. enter the left door. 2. enter the right door. 3. leave.")
        user_choice = Choices()
        if user_choice == '1':
            print("You enter the left door and find a room full of guards! They capture you and take you to jail. GAME OVER")
        elif user_choice == '2':
            print("You enter the right door and find a treasure room with a door! 1. Take the treasure and leave. 2. Set fire to the room. 3. Leave it alone and enter the door on the right.")
            user_choice = Choices()
            if user_choice == '1':
                print("You take the treasure and leave, but the guards catch you! GAME OVER!")
            elif user_choice == '2':
                print("You set fire to the room, but the fire spreads and you are trapped! GAME OVER!")
            elif user_choice == '3':
                print("You enter the door and find the princess! You save her and escape! YOU WIN!")
            else:
                print("Invalid choice, please select a valid option.")
        elif user_choice == '3':
            print("You leave the castle, the princess is still trapped! GAME OVER!")
        else:
            print("Invalid choice, please select a valid option.")
    elif user_choice == '3':
        print("You sneak in through a hole in the wall, a guard stands in front of a door! 1. sneak up to the guard and take him out. 2. sneak past and enter the door. 3. throw caution to the wind and scream attack the guard.")
        user_choice = Choices()
        if user_choice == '1':
            print("You sneak up to the guard and take him out, you enter the door and find a hallway, wait, someone is coming down!  Quick, do something!  1. hide in the bottom of the stairwell and hope the guard walks past. 2. throw caution to the wind and yell at the guard. 3. run past the guard, hoping they are looking somewhere else.")
            user_choice = Choices()
            if user_choice == '1':
                print("You hide in the bottom of the stairwell, the guard walks past and you are able to continue on your way! You find the princess and save her! YOU WIN!")
            elif user_choice == '2':
                print("You throw caution to the wind and yell at the guard, he is startled and calls for backup! GAME OVER!")
            elif user_choice == '3':
                print("You run past the guard, but he obviously catches you! GAME OVER!")
            else:
                print("Invalid choice, please select a valid option.")
        elif user_choice == '2':
            print("You sneak past the guard, but he notices you and raises the alarm.  GAME OVER!")
        elif user_choice == '3':
            print("You scream attack and charge at the guard, he blocks easily, do you focus on attack or defense?")
            user_choice = Choices()
            if user_choice == '1':
                print("You focus on attack, but the guard is too strong! GAME OVER!")
            elif user_choice == '2':
                print("You focus on defense, easily blocking the guard's attacks, you defeat him.  Now only one thing remains in your way, you cross the door and a dragon is in front of you! 1. engage the dragon, throwing your life away. 2. avoid its attacks and focus on saving the princess. 3. run away, leaving the castle behind.")
                user_choice = Choices()
                if user_choice == '1':
                    print("You engage the dragon, you dodge and weave its attacks, occasionally getting hit, but you blow back and eventually defeat it.  The princess is free!  YOU WIN!")
                elif user_choice == '2':
                    print("You avoid the dragon's attacks and find the princess! You save her and escape! YOU WIN!")
                elif user_choice == '3':
                    print("You run away, leaving the castle behind. The princess is still trapped! GAME OVER!")
                else:
                    print("Invalid choice, please select a valid option.")
            elif user_choice == '3':
                print("You try to run away, but the guard catches you! GAME OVER!")
    else:
        print("Invalid choice, please select a valid option.")

elif user_choice == '2':
    print("You chose to cause chaos!  You find your way into a bar.  What would you like to do?  1. Just- kill a guy. 2. set fire to the tavern. 3. Bring peace.")
    user_choice = Choices()
    if user_choice == '1':
        print("You chose to just- kill a guy.  You walk up to a random patron and stab them!  The bar erupts into chaos, guards come in and arrest you. You are now in jail. 1. Try to pick the lock and leave. 2. live out your time in jail. 3. try to kill a guard and get his key")
        user_choice = Choices()
        if user_choice == '1':
            print("You try to pick the lock, but fail and are caught! GAME OVER!")
        elif user_choice == '2':
            print("You live out your time in jail, 50 years pass until you are let out.  1. find another guy. 2. live out your life peacefully. 3. go on a rampage!")
            user_choice = Choices()
            if user_choice == '1':
                print("You find another guy and kill him!  You are arrested and put back in jail where you slowly age and die. GAME OVER")
            elif user_choice == '2':
                print("You live out your life peacefully, eventually dying of old age. THE END.")
            elif user_choice == '3':
                print("You go on a rampage, killing everyone in sight!  You stab and stab and stab until eventually there are no more guards, you stand over the pile and scream into the heavens.  YOU WIN!")
            else:
                print("Invalid choice, please select a valid option.")
        elif user_choice == '3':
            print("You try to kill a guard and get his key, but fail and are caught! GAME OVER!")
        else:
            print("Invalid choice, please select a valid option.")
    elif user_choice == '2':
        print("You chose to set fire to the tavern.  You throw a torch into the bar, setting it ablaze!  The bar burns down, but you are able to escape! YOU WIN!")
    elif user_choice == '3':
        print("You chose to bring peace.  You stand on a table and give a rousing speech about peace and love.  The patrons are moved by your words and the bar becomes a peaceful place. Some people seem to start to think of you as a god.  1. play into it. 2. correct them. 3. kill them.")
        user_choice = Choices()
        if user_choice == '1':
            print("You play into it, eventually becoming a cult leader.  You lead your followers to do great things, eventually becoming a powerful figure in the land. YOU WIN!")
        elif user_choice == '2':
            print("You correct them, but they don't believe you and think you are just being humble.  You have a cult forced upon you. A voice whispers in your mind: 'end them and rise to powerful new heights' 1. Listen to the voice. 2. Run away and move to a new land. 3. Become a cult leader")
            user_choice = Choices()
            if user_choice == '1':
                print("You listen to the voice, you kill your followers and take their power.  You become a dark god, ruling with an iron fist. YOU WIN!")
            elif user_choice == '2':
                print("You run away and move to a new land, but the voice follows you.  It whispers in your mind, driving you mad.  You eventually snap and are put in an asylum. GAME OVER!")
            elif user_choice == '3':
                print("You become a cult leader, but the voice in your head drives you to madness.  You eventually become a god in the minds of men all over the kingdom.  The voice never came back.  You die a god, remembered for all time. YOU WIN!")
            else:
                print("Invalid choice, please select a valid option.")
        elif user_choice == '3':
            print("You kill them, but they are too many and you are overwhelmed! GAME OVER!")
    else:
        print("Invalid choice, please select a valid option.")
elif user_choice == '3':
    print("You find yourself on a spectral staircase leading to the heavens, what do you do! 1. Charge Forward, scared by nothing. 2. slowly approach, caution in your steps. 3. Jump off the side, aint no way im doing that.")
    user_choice = Choices()
    if user_choice == '1':
        print("You charge forward, but a great beast appears!  It is the guardian of the heavens!  Do you fight it or try to reason with it?  1. Fight it. 2. Reason with it. 3. Run away.")
        user_choice = Choices()
        if user_choice == '1':
            print("You fight the beast, after a long battle you slay it, returning the world to a better place.  YOU WIN!")
        elif user_choice == '2':
            print("You reason with the beast, it sees your good heart and lets you pass! YOU WIN!")
        elif user_choice == '3':
            print("You run away, but the beast catches you and drags you back! GAME OVER!")
        else:
            print("Invalid choice, please select a valid option.")
    elif user_choice == '2':
        print("You slowly approach, but a great beast appears!  It is the guardian of the heavens!  Do you fight it or try to reason with it?  1. Fight it. 2. Reason with it. 3. Run away.")
        user_choice = Choices()
        if user_choice == '1':
            print("You fight the beast, but it is too strong! GAME OVER!")
        elif user_choice == '2':
            print("You reason with the beast, it sees your good heart and lets you pass! YOU WIN!")
        elif user_choice == '3':
            print("You run away, but the beast catches you and drags you back! GAME OVER!")
        else:
            print("Invalid choice, please select a valid option.")
    elif user_choice == '3':
        print("You jump off the side, falling to your death! GAME OVER!")
    else:
        print("Invalid choice, please select a valid option.")
else:
    print("Invalid choice, please select a valid option.")