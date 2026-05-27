import random
import time
#geodude
pokemon_level=1
pokemon_name=("Geodude")
day=1
mood=3
#pokemon evolutions
def geodude():
    print((r"                                           _,.---.\n"))
    print((r"                                       _,-'       `.\n"))
    print((r"                                    _,'  ,          \\\n"))
    print((r"                                  ,'  _,'   .        `.\n"))
    print((r"                                 /  ,'     ,'          `.\n"))
    print((r"        __                       .,'    _,'              `.\n"))
    print((r"   _,..'  `-....___              :    ,'     '             \\\n"))
    print((r" ,'   /            :             /`.,'      /               `\n"))
    print((r"/    /  ._         |         __..|  `.    .'       ,         `.\n"))
    print((r"|   |   ,'\"--._    |      ,-'    `-._`.,-'       ,:            .\n"))
    print((".'\\   \\     _,'.    `'___.'           `\"`.     _,' /            |\n"))
    print(("|  \\   \\---'       ,\"'  .-\"\"'\"----.       `.  '  ,'             |\n"))
    print((r"`. `-.'          /    /                    `-..^._             '\n"))
    print((r"  |._|    _.    /    /                            `._           .\n"))
    print((r"  `...:--'--+..'   ,'                              /            |\n"))
    print((r"      '._  `|   ,-'       _..._                   j     \\       |\n"))
    print((r"        |` |   /       ,-'     `-.__              |      L      |\n"))
    print((r"        |  |  /      ,'                           |      |      |\n"))
    print((r"        |_,'        /         _,-                  .     |      |\n"))
    print((r"       ,'  ,   |  ,'        ,|            ,..._     \\    |      '\n"))
    print((r"      ,     \\ j  '       _.\" |           /     `-.__'    '    ,'\n"))
    print((r"       +._   '|       ,'|    |          /        ,'    .'    /\n"))
    print((r"       |  `._  `-' .:|  |    '.       -'        '           j\n"))
    print((r"       '    |`    ' |'  |     |                             |\n"))
    print((r"        `.  |       |--'     _|        .                    |\n"))
    print((r"          \\ |       '----'\"\"\"           \\      __,....-+----'\n"))
    print((r"          | '                            `---\"\"      .'\n"))
    print((r"          `. `.                                     ,\n"))
    print((r"            `\" \\_...-\"\"\"'--..         _+          ,'\n"))
    print((r"                 '            -.'  `-'  `.  .\"-..'\n"))
    print((r"                  `-..._            _____,.'\n"))
    print((r"                        `--.....,-\"' mh\n"))
def graveler():
    print((r"              __..  ,..--+'\"\"--.._\n"))
    print((r"           ,-'    \\_|_...'        |\n"))
    print((r"    ,'\\  ,'`.,----\"    '          |.._\n"))
    print((r"   /  _\\_'   `.                _,.+.  `-.___\n"))
    print((r"   |          |           ,.--'     \\       `.\n"))
    print((r" /'|          |\\,-.       |          `\"--.    `.\n"))
    print((r"|  |          |/   \\                      :     |\n"))
    print((r"|  '          /    '                      |     |\n"))
    print((r"`.|         ,'    /                       '     `\n"))
    print(("|\"j               _,\\                             \\\n"))
    print(("| /  ,          -'   \\                             \\\n"))
    print((r"|  '/     _.-       |            _,.               `..\n"))
    print((".'| /   ,-'/     --- `         -\"'   `.                |\n"))
    print((r"`| `--d  |         __        __       |        __     |\n"))
    print((r"/    /...'   .  ,\"'  .         `.    .'          \\    |\n"))
    print(("'..-----.._ ,'   |    '           \\    `           |   |\n"))
    print((r"  |/  _,.-'     '                      \\          /  ,'\n"))
    print((r" /'\"\"'                      .\"\\         \\       ,'   |\n"))
    print((r"  -...--.__                 `  \\        _\\..     \\   `.\n"))
    print((r"   `.                        \\\"        :   |     |   /\n"))
    print((r"    |    _..-.    ,..-.       `.    ..\"    `     /  .'\n"))
    print((r"  ,-|   |     `---;             |           `.  '   |\n"))
    print((r"  \\  `. `---._ '\"\"`---.         |             | __.-'\n"))
    print((r"  |..\"|+.\"`-'        /         j.            /  |\n"))
    print((r"   `. | \\          \"'      _.' '|           /  /\n"))
    print((r"    |\"\"`.`\"'          __,\"\"  __.-          j ,'\n"))
    print((r"    .--- \\ `--------\"'      ,              +'\n"))
    print((r"    |__,' `+.          .    |.            |\n"))
    print((r"  ,'  |     \\`-.___,-' `.__.' `.          |\n"))
    print((r"  |._,'   | |   |         |   ,'\\    '.   '\n"))
    print((r"  |\"`.--|-+.' _.'         |`..  /`--/ :.-.|\n"))
    print((r"  '  |  \\  |,'.. _     .-' _ .-'   /.-'  /\n"))
    print((r"   `-'   `.|_(._|______|_ /  '.__,' \\,...'\n"))
    print((r"                         `\"-------'\" mh\n"))
def golem():
    print((r"                           _____   ____\n"))
    print((r"                      _,.,|     `\"`-.._`--._\n"))
    print((r"                   _,\" ,j |            `\"-. `-,\n"))
    print((r"                _,\"_,-' ' |._              `.  \\`.\n"))
    print((r"              ,' ,',.....L   `-._            \\  . `.\n"))
    print((r"            .' ,\"'\"`.__  |       `-.._        | |   \\\n"))
    print((r"  ,.._     ,'-/     '  `.|..'\"\"|`._   `-.___.-','-._ `.\n"))
    print((r",' . _>-.._/ /     /    /   `-.' \\ `-._  |   ,'     `-..\n"))
    print((r"/,..|`._'  / /     /   ,'   _ _\\   `.   `-:..'          `\\\n"))
    print((r"''  | .--./ /     /   / ,'\"\"|/ .'\"\"'\\`.._ |  \\       |\n"))
    print((r" /'`.   / |`...+.   /.' _.`+._ `._/ \\'| `|\\  `.____        |\n"))
    print((r"/,..:.-+ _|.-\"'\"\"`./__.\"      `.|    j   `.\\  /---._\"---.|`.\n"))
    print((r"'     _:\"    ____  | |          `+---'     `\\/       \"-._| |\n"))
    print((r"    ,'    ,+\"  |   ' '.           \\`.       |            `.|\n"))
    print((r"   .     d |  /     \\  \\          |  \\      |             ||\n"))
    print((r"   |   _/..+.'       \\  \\      __,^.  '._   |            j |\n"))
    print((r"  ,'_,'        ___    \\  `----\" ,.--`+..,.-'+`-.._       | |\n"))
    print((r" ',\"     ____,'/     / +...--'_,.--\"'||       '._ `-..__/ /\n"))
    print((r"  `...--\"'|  .'   _,'| / ..-'\"       ||          `.    / |\n"))
    print((r"         ,'./ ,.-'   |j |          __||          .'`,\"__.'\n"))
    print((r"         \\__.'\\     j | |        ,'    `-.     ,\" ,'.\" .'\n"))
    print((r"             \\|     | 'j       ,'         `. ,' .',' .'\n"))
    print((r"            . `.____|/ |__    :            |`,-'.'_.\"\n"))
    print((r"            '.  `._ _.\"-._`-._|            +----'\"\n"))
    print((r"              `.   `\"\"-.._`-._|            |\n"))
    print((r"               |          `<\" `.           |\n"))
    print((r"               /            `.  `.         '\n"))
    print((r"          ,.\":\"_,-           |,..'          `._\n"))
    print((r"         '.__|' ,--.    __,.\"'> .             /`.\n"))
    print((r"             '\"\"`---`'\"\"  \\_.' _|-\":__,....--'\"''\n"))
    print((r"                            `-',..-' mh\n"))
#pokemon menu system
def info():
    global day
    global pokemon_level
    global pokemon_name
    global mood
    global mood_name

    if pokemon_name=="Geodude":
        if pokemon_level==25:
            pokemon_name="Graveler"
    if pokemon_name=="Graveler":
        if pokemon_level==50:
            pokemon_name="Golem"
    print(f"Day {day}                        Name: {pokemon_name}")
    print(f"Level: {pokemon_level}                        Mood: {mood_name}")
    if pokemon_level<25:
        geodude()
    elif pokemon_level<50:
        graveler()
    else:
        golem()
def train():
    global day
    global pokemon_level
    global pokemon_name
    if random.randint(1,4)==1:
        print(f"{pokemon_name} punched some logs in the forest!")
    elif random.randint(1,4)==2:
        print(f"{pokemon_name} traversed the mountains!")
    elif random.randint(1,4)==3:
        print(f"{pokemon_name} did 50 push-ups!")
    else:
        print(f"{pokemon_name} was helped by some fellow Pokemon!")
    print("Level increased by 1!")
    pokemon_level+=1
    day+=1
def battle():
    global day
    global pokemon_level
    global pokemon_name
    global mood
    print("You went up against a Gym Partner!")
    mini_value=day
    if day<4:
        mini_value=4
    trainer_level=random.randint(mini_value-3,pokemon_level+1)
    print(f"Gym Partner set out a level {trainer_level} pokemon!")
    print(f"Go, {pokemon_name}!")
    #if player wins or loses
    #5 win 5 lose on even levels
    #7 win 3 lose player advantage
    #3 win 7 lose player disadvantage
    win_lose=random.randint(1,10)
    if mood<=2:
        win_lose+=1
    elif mood>=4:
        win_lose-=1
    print("...")
    time.sleep(2.5)
    if pokemon_level>trainer_level:
        if trainer_level<pokemon_level-2:
            if win_lose<=9:
                print(f"{pokemon_name} beat Gym Partner!")
                print("Level increased by 2!")
                pokemon_level+=2
                print(f"{pokemon_name}'s mood increased!")
                mood+=1
            else:
                print(f"Oh no! {pokemon_name} has fainted!")
                print(f"You rush {pokemon_name} to the nearest pokecenter.")
                print(f"{pokemon_name}'s mood decreased.")
                mood-=1
        else:
            if win_lose<=7:
                print(f"{pokemon_name} beat Gym Partner!")
                print("Level increased by 2!")
                pokemon_level+=2
                print(f"{pokemon_name}'s mood increased!")
                mood+=1
            else:
                print(f"Oh no! {pokemon_name} has fainted!")
                print(f"You rush {pokemon_name} to the nearest pokecenter.")
                print(f"{pokemon_name}'s mood decreased.")
                mood-=1
    elif pokemon_level<trainer_level:
        if win_lose<=3:
            print(f"{pokemon_name} beat Gym Partner!")
            print("Level increased by 2!")
            pokemon_level+=2
            print(f"{pokemon_name}'s mood increased!")
            mood+=1
        else:
            print(f"Oh no! {pokemon_name} has fainted!")
            print(f"You rush {pokemon_name} to the nearest pokecenter.")
            print(f"{pokemon_name}'s mood decreased.")
            mood-=1
    elif pokemon_level==trainer_level:
        if win_lose<=5:
            print(f"{pokemon_name} beat Gym Partner!")
            print("Level increased by 2!")
            pokemon_level+=2
            print(f"{pokemon_name}'s mood increased!")
            mood+=1
        else:
            print(f"Oh no! {pokemon_name} has fainted!")
            print(f"You rush {pokemon_name} to the nearest pokecenter.")
            print(f"{pokemon_name}'s mood decreased.")
            mood-=1
    day+=1
def final_battle():
    global day
    global pokemon_level
    global pokemon_name
    print("You challenged Pokemon Champion Red!")
    if day<30:
        champ_level=day*2
    else:
        champ_level=random.randint(day,pokemon_level+1)
    print(f"Champion Red sent out his level {champ_level} Charizard!")
    print(f"Go {pokemon_name}")
    print("...")
    time.sleep(3)
    win_rate=random.randint(1,20)
    if mood<=2:
        win_rate+=3
    if mood>=4:
        win_rate-=2
    #2/20 to win if <5 of champ
    #6/20 to win if < to champ
    #10/20 to win if = to champ
    #15/20 to win if > to champ
    if pokemon_level<champ_level:
        if pokemon_level+5<champ_level:
            if win_rate<=2:
                print("CONGRATUATIONS!")
                print(f"Despite all odds, {pokemon_name} managed to win the Championships and beat Red!")
                info()
                print("YOU WIN!")
            else:
                print("Your journey ends here.")
                print("You somehow decided to challenge the Champion underleveled and predictability lost.")
                info()
                print("YOU LOSE!")
        else:
            if win_rate<=6:
                print("Your journey ends here.")
                print(f"Your {pokemon_name} barely managed to beat Champion Red's Charizard!")
                info()
                print("YOU WIN")
            else:
                print("Your journey ends here.")
                print(f"Champion Red managed to beat your {pokemon_name}.")
                print("Congrats on making it this far, but this is where it ends.")
                info()
                print("YOU LOSE")
    if pokemon_level>champ_level:
            if win_rate<=15:
                print("Your journey ends here.")
                print(f"You trained hard and {pokemon_name} managed beat the Champion!")
                print("Congratuations!")
                info()
                print("YOU WIN")
            else:
                print("Your journey ends here.")
                print(f"Despite everything, Champion Red managed to defeat {pokemon_name}.")
                info()
                print("YOU LOSE")
    if pokemon_level==champ_level:
        if win_rate<=10:
            print("Your journey ends here.")
            print(f"Your {pokemon_name} barely managed to beat Champion Red's Charizard!")
            print("Congratuation!")
            info()
            print("YOU WIN")
        else:
            print("Your journey end here.")
            print(f"It was a hard battle, but eventually Champion Red's Charizard managed to beat your {pokemon_name}")
            print("Congrats on making it this far, but this is where it ends.")
            info()
            print("YOU LOSE")

#game
def game_main():
    global pokemon_name
    global mood
    global mood_name
    global pokemon_level
    print(f"You got your very first pokemon, Geodude!")
    print("What will you name them? (Say no to skip)")
    naming=input(": ")
    if naming.title().strip()=="No":
        pokemon_name="Geodude"
    elif naming.title().strip()!="Geodude":
        pokemon_name=naming
    print("Your job is to beat the final Gym Battle! Good Luck!")
    #game function
    level_up_status=1
    while True:
        if mood<=1:
            mood_name="Awful"
            mood=1
        elif mood==4:
            mood_name="Good"
        elif mood==3:
            mood_name="Normal"
        elif mood==2:
            mood_name="Bad"
        elif mood>=5:
            mood_name="Great"
            mood=5

        if pokemon_level>=25 and level_up_status==1:
            print(f"Congratuations! Your {pokemon_name} evolved into a Graveler!")
            level_up_status=2
        if pokemon_level>=50 and level_up_status==2:
            print(f"Congratuations! Your {pokemon_name} evolved into a Golem!")
            level_up_status=0
        print("What will you do?")
        print("Info, Train, Gym Battle, Final Battle, or Exit?")

        action=input(": ")
        if action.title().strip()=="Info":
            info()
        elif action.title().strip()=="Train":
            train()
        elif action.title().strip()=="Exit" or action.title().strip()=="End":
            break
        elif action.title().strip()=="Gym Battle" or action.title().strip()=="Gym" or action.title().strip()=="Battle":
            battle()
        elif action.title().strip()=="Final Battle" or action.title().strip()=="Final":
            final_battle()
            break

game_main()
