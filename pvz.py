#pvz-like game in terminal
import random

#dictionary/tutorial
def dictionary():
    print("Plant Handbook (plant), Zombie Bestiary (zombie), or Shortcut Guidebook (short)?")
    dict_choice=input(": ")
    if dict_choice.lower().strip()=="plant" or "p" in dict_choice.lower().strip():
        print("Plant Action: Plants troop at an unblocked furthest left tile (▯ ) of a specified lane")
        print("Plant Sun (☀️ ): Places a sun. Passively add +3 energy every turn")
        print("Plant Star (🌟): Places a star. The star moves forward a tile per turn")
        print(f"Plant Moon (🌙): Places a moon. Launches a star (🌟) every {moons-1} turns")
        print(f"""Plant Heart (❤️ ): Places a heart. Launches a heart (❥) every {hearts-1} turns.
              When a heart is placed directly in front of another heart, both combine and create a double heart (💕).
              Double heart can launch a heart (❥) every {dou_hearts-1} turns.""")
        print("Plant Bomb (💣): Instantly wipes a lane of both zombies and plants.")
        print("Plant Lightning (⚡): Places a lightning. After a turn, wipes out only zombies in a lane. Can get destroyed.")
        print("{Scroll up}")
    elif dict_choice.lower().strip()=="zombie" or "z" in dict_choice.lower().strip():
        print("Zombies' actions always goes first before plants' actions.")
        print("Zombie (Z): Move one tile (▯ ) per turn. Has 1 hp. Can instantly destroy a plant directly in front of it.")
        print("Shielded Zombie ([Z): Has 2 hp. After first hit, loses its shield.")
        print("Speed Zombie (Z=): Moves two tiles (▯ ) per turn. Can run past other zombies.")
        print("Space Zombie (X): A regular zombie. Can nullify any star that hits it.")
        print("Boss Zombie (Bz): Has 3 hp. Cannot be insta-killed by bomb (💣) or lightning (⚡). Can trample plants.")
        print("{Scroll up}")
    elif dict_choice.lower().strip()=="short" or "s" in dict_choice.lower().strip():
        print("Gain Energy: [gain] [energy] [e]")
        print("Dictonary: [dict]")
        print("Plant Sun: [sun]")
        print("Plant Star: [star]")
        print("Plant Moon: [moon]")
        print("Plant Heart: [heart]")
        print("Plant Bomb: [bomb]")
        print("Plant Lightning: [lightning] [light]")
        print("{Scroll up}")

#plant func
def sun(lane):
    global en
    global turn_end
    global sun_cost
    if lane=="1":
        for i in range(len(lane_1)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_1[i]=="🌟":
                lane_1[i]="☀️🌟"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_1[i]=="❥":
                lane_1[i]="☀️❥"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_1[i]=="▯":
                lane_1[i]="☀️"
                en-=sun_cost
                sun_cost+=2
                break
            elif "z" in lane_1[i].lower() or lane_1[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="2":
        for i in range(len(lane_2)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_2[i]=="🌟":
                lane_2[i]="☀️🌟"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_2[i]=="❥":
                lane_2[i]="☀️❥"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_2[i]=="▯":
                lane_2[i]="☀️"
                en-=sun_cost
                sun_cost+=2
                break
            elif "z" in lane_2[i].lower() or lane_2[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="3":
        for i in range(len(lane_3)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_3[i]=="🌟":
                lane_3[i]="☀️🌟"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_3[i]=="❥":
                lane_3[i]="☀️❥"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_3[i]=="▯":
                lane_3[i]="☀️"
                en-=sun_cost
                sun_cost+=2
                break
            elif "z" in lane_3[i].lower() or lane_3[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="4":
        for i in range(len(lane_4)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_4[i]=="🌟":
                lane_4[i]="☀️🌟"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_4[i]=="❥":
                lane_4[i]="☀️❥"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_4[i]=="▯":
                lane_4[i]="☀️"
                en-=sun_cost
                sun_cost+=2
                break
            elif "z" in lane_4[i].lower() or lane_4[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="5":
        for i in range(len(lane_5)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_5[i]=="🌟":
                lane_5[i]="☀️🌟"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_5[i]=="❥":
                lane_5[i]="☀️❥"
                en-=sun_cost
                sun_cost+=2
                break
            elif lane_5[i]=="▯":
                lane_5[i]="☀️"
                en-=sun_cost
                sun_cost+=2
                break
            elif "z" in lane_5[i].lower() or lane_5[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break

def star(lane):
    global en
    global turn_end
    global star_cost
    if lane=="1":
        for i in range(len(lane_1)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_1[i]=="▯":
                lane_1[i]="🌟"
                en-=star_cost
                star_cost+=5
                break
            elif "z" in lane_1[i].lower() or lane_1[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="2":
        for i in range(len(lane_2)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_2[i]=="▯":
                lane_2[i]="🌟"
                en-=star_cost
                star_cost+=5
                break
            elif "z" in lane_2[i].lower() or lane_2[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="3":
        for i in range(len(lane_3)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_3[i]=="▯":
                lane_3[i]="🌟"
                en-=star_cost
                star_cost+=5
                break
            elif "z" in lane_3[i].lower() or lane_3[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="4":
        for i in range(len(lane_4)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_4[i]=="▯":
                lane_4[i]="🌟"
                en-=star_cost
                star_cost+=5
                break
            elif "z" in lane_4[i].lower() or lane_4[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="5":
        for i in range(len(lane_5)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_5[i]=="▯":
                lane_5[i]="🌟"
                en-=star_cost
                star_cost+=5
                break
            elif "z" in lane_5[i].lower() or lane_5[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break

def moon(lane):
    global en
    global turn_end
    global moon_cost
    if lane=="1":
        for i in range(len(lane_1)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_1[i]=="🌟":
                lane_1[i]="🌙🌟"
                ghost_lane_1[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_1[i]=="❥":
                lane_1[i]="🌙❥"
                ghost_lane_1[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_1[i]=="▯":
                lane_1[i]="🌙"
                ghost_lane_1[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif "z" in lane_1[i].lower() or lane_1[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="2":
        for i in range(len(lane_2)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_2[i]=="🌟":
                lane_2[i]="🌙🌟"
                ghost_lane_2[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_2[i]=="❥":
                lane_2[i]="🌙❥"
                ghost_lane_2[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_2[i]=="▯":
                lane_2[i]="🌙"
                ghost_lane_2[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif "z" in lane_2[i].lower() or lane_2[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="3":
        for i in range(len(lane_3)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_3[i]=="🌟":
                lane_3[i]="🌙🌟"
                ghost_lane_3[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_3[i]=="❥":
                lane_3[i]="🌙❥"
                ghost_lane_3[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_3[i]=="▯":
                lane_3[i]="🌙"
                ghost_lane_3[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif "z" in lane_3[i].lower() or lane_3[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="4":
        for i in range(len(lane_4)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_4[i]=="🌟":
                lane_4[i]="🌙🌟"
                ghost_lane_4[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_4[i]=="❥":
                lane_4[i]="🌙❥"
                ghost_lane_4[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_4[i]=="▯":
                lane_4[i]="🌙"
                ghost_lane_4[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif "z" in lane_4[i].lower() or lane_4[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="5":
        for i in range(len(lane_5)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_5[i]=="🌟":
                lane_5[i]="🌙🌟"
                ghost_lane_5[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_5[i]=="❥":
                lane_5[i]="🌙❥"
                ghost_lane_5[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif lane_5[i]=="▯":
                lane_5[i]="🌙"
                ghost_lane_5[i]=moons
                en-=moon_cost
                moon_cost+=3
                break
            elif "z" in lane_5[i].lower() or lane_5[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break

def heart(lane):
    global en
    global turn_end
    global heart_cost
    if lane=="1":
        for i in range(len(lane_1)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif "❤️" in lane_1[i-1]:
                lane_1[i-1]=lane_1[i-1].translate(heart_upgrade)
                ghost_lane_1[i-1]=dou_hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_1[i]=="🌟":
                lane_1[i]="❤️🌟"
                ghost_lane_1[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_1[i]=="❥":
                lane_1[i]="❤️❥"
                ghost_lane_1[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_1[i]=="▯":
                lane_1[i]="❤️"
                ghost_lane_1[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif "z" in lane_1[i].lower() or lane_1[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="2":
        for i in range(len(lane_2)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif "❤️" in lane_2[i-1]:
                lane_2[i-1]=lane_2[i-1].translate(heart_upgrade)
                ghost_lane_2[i-1]=dou_hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_2[i]=="🌟":
                lane_2[i]="❤️🌟"
                ghost_lane_2[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_2[i]=="❥":
                lane_2[i]="❤️❥"
                ghost_lane_2[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_2[i]=="▯":
                lane_2[i]="❤️"
                ghost_lane_2[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif "z" in lane_2[i].lower() or lane_2[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="3":
        for i in range(len(lane_3)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif "❤️" in lane_3[i-1]:
                lane_3[i-1]=lane_3[i-1].translate(heart_upgrade)
                ghost_lane_3[i-1]=dou_hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_3[i]=="🌟":
                lane_3[i]="❤️🌟"
                ghost_lane_3[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_3[i]=="❥":
                lane_3[i]="❤️❥"
                ghost_lane_3[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_3[i]=="▯":
                lane_3[i]="❤️"
                ghost_lane_3[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif "z" in lane_3[i].lower() or lane_3[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="4":
        for i in range(len(lane_4)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif "❤️" in lane_4[i-1]:
                lane_4[i-1]=lane_4[i-1].translate(heart_upgrade)
                ghost_lane_4[i-1]=dou_hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_4[i]=="🌟":
                lane_4[i]="❤️🌟"
                ghost_lane_4[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_4[i]=="❥":
                lane_4[i]="❤️❥"
                ghost_lane_4[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_4[i]=="▯":
                lane_4[i]="❤️"
                ghost_lane_4[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif "z" in lane_4[i].lower() or lane_4[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="5":
        for i in range(len(lane_5)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif "❤️" in lane_5[i-1]:
                lane_5[i-1]=lane_5[i-1].translate(heart_upgrade)
                ghost_lane_5[i-1]=dou_hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_5[i]=="🌟":
                lane_5[i]="❤️🌟"
                ghost_lane_5[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_5[i]=="❥":
                lane_5[i]="❤️❥"
                ghost_lane_5[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif lane_5[i]=="▯":
                lane_5[i]="❤️"
                ghost_lane_5[i]=hearts
                en-=heart_cost
                heart_cost+=3
                break
            elif "z" in lane_5[i].lower() or lane_5[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break

def bomb(lane):
    global en
    global turn_end
    global ghost_lane_1
    global ghost_lane_2
    global ghost_lane_3
    global ghost_lane_4
    global ghost_lane_5
    global bomb_cost
    if lane=="1":
        for i in range(len(lane_1)):
            if i<14:
                if lane_1[i]=="bz":
                    lane_1[i]="z"
                elif lane_1[i]=="Bz":
                    lane_1[i]="bz"
                else:
                    lane_1[i]="▯"
            else:
                if lane_1[i]=="|bz":
                    lane_1[i]="|z"
                elif lane_1[i]=="|Bz":
                    lane_1[i]="|bz"
                else:
                    lane_1[i]="|▯"
        ghost_lane_1=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        en-=bomb_cost
        bomb_cost+=15
    elif lane=="2":
        for i in range(len(lane_2)):
            if i<14:
                if lane_2[i]=="bz":
                    lane_2[i]="z"
                elif lane_2[i]=="Bz":
                    lane_2[i]="bz"
                else:
                    lane_2[i]="▯"
            else:
                if lane_2[i]=="|bz":
                    lane_2[i]="|z"
                elif lane_2[i]=="|Bz":
                    lane_2[i]="|bz"
                else:
                    lane_2[i]="|▯"
        ghost_lane_2=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        en-=bomb_cost
        bomb_cost+=15
    elif lane=="3":
        for i in range(len(lane_3)):
            if i<14:
                if lane_3[i]=="bz":
                    lane_3[i]="z"
                elif lane_3[i]=="Bz":
                    lane_3[i]="bz"
                else:
                    lane_3[i]="▯"
            else:
                if lane_3[i]=="|bz":
                    lane_3[i]="|z"
                elif lane_3[i]=="|Bz":
                    lane_3[i]="|bz"
                else:
                    lane_3[i]="|▯"
        ghost_lane_3=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        en-=bomb_cost
        bomb_cost+=15
    elif lane=="4":
        for i in range(len(lane_4)):
            if i<14:
                if lane_4[i]=="bz":
                    lane_4[i]="z"
                elif lane_4[i]=="Bz":
                    lane_4[i]="bz"
                else:
                    lane_4[i]="▯"
            else:
                if lane_4[i]=="|bz":
                    lane_4[i]="|z"
                elif lane_4[i]=="|Bz":
                    lane_4[i]="|bz"
                else:
                    lane_4[i]="|▯"
        ghost_lane_4=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        en-=bomb_cost
        bomb_cost+=15
    elif lane=="5":
        for i in range(len(lane_5)):
            if i<14:
                if lane_5[i]=="bz":
                    lane_5[i]="z"
                elif lane_5[i]=="Bz":
                    lane_5[i]="bz"
                else:
                    lane_5[i]="▯"
            else:
                if lane_5[i]=="|bz":
                    lane_5[i]="|z"
                elif lane_5[i]=="|Bz":
                    lane_5[i]="|bz"
                else:
                    lane_5[i]="|▯"
        ghost_lane_5=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        en-=bomb_cost
        bomb_cost+=15

def light(lane):
    global en
    global turn_end
    global light_cost
    if lane=="1":
        for i in range(len(lane_1)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_1[i]=="🌟" or lane_1[i]=="❥" or lane_1[i]=="▯":
                lane_1[i]="⚡"
                ghost_lane_1[i]=1
                en-=light_cost
                light_cost+=15
                break
            elif "z" in lane_1[i].lower() or lane_1[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="2":
        for i in range(len(lane_2)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_2[i]=="🌟" or lane_2[i]=="❥" or lane_2[i]=="▯":
                lane_2[i]="⚡"
                ghost_lane_2[i]=1
                en-=light_cost
                light_cost+=15
                break
            elif "z" in lane_2[i].lower() or lane_2[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="3":
        for i in range(len(lane_3)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_3[i]=="🌟" or lane_3[i]=="❥" or lane_3[i]=="▯":
                lane_3[i]="⚡"
                ghost_lane_3[i]=1
                en-=light_cost
                light_cost+=15
                break
            elif "z" in lane_3[i].lower() or lane_3[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="4":
        for i in range(len(lane_4)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_4[i]=="🌟" or lane_4[i]=="❥" or lane_4[i]=="▯":
                lane_4[i]="⚡"
                ghost_lane_4[i]=1
                en-=light_cost
                light_cost+=15
                break
            elif "z" in lane_4[i].lower() or lane_4[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break
    elif lane=="5":
        for i in range(len(lane_5)):
            if i==14:
                print("")
                print("\"No more space!\"")
                print("")
                turn_end=False
            elif lane_5[i]=="🌟" or lane_5[i]=="❥" or lane_5[i]=="▯":
                lane_5[i]="⚡"
                ghost_lane_5[i]=1
                en-=light_cost
                light_cost+=15
                break
            elif "z" in lane_5[i].lower() or lane_5[i]=="X":
                print("")
                print("\"Can't plant on zombies!\"")
                print("")
                turn_end=False
                break

"☀️🌟❤️💕❥🌙💣⚡"
"🌙 🌕"
"❤️ 💗"
"💕 💞"
"Z [Z Z= X Bz"
"Bz bz z"

#       "▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","|▯"
lane_1=["▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","|▯"]
lane_2=["▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","|▯"]
lane_3=["▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","|▯"]
lane_4=["▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","|▯"]
lane_5=["▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","▯","|▯"]


ghost_lane_1=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
ghost_lane_2=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
ghost_lane_3=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
ghost_lane_4=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
ghost_lane_5=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

#turns before proj -1
moons=5
hearts=8
dou_hearts=5
#plant costs
sun_cost=8
star_cost=15
moon_cost=20
heart_cost=20
bomb_cost=30
light_cost=60
turn=0
en=0
pIn=""
turn_end=True
#filters for all plant/lane assets
line_begone=str.maketrans("|", " ")
star_begone=str.maketrans("🌟"," ")
heart_proj_begone=str.maketrans("❥"," ")
heart_upgrade=str.maketrans("❤️","💕❥")
heart_replace=str.maketrans("❤️","💗 ")
dou_heart_replace=str.maketrans("💕","💞")
moon_replace=str.maketrans("🌙","🌕")

zom_win_list=["🧠","🍴"]
print("")
print("\"Remember your goal. SURVIVE.\"")
print("")
while True:
    #turn system
    if turn_end==True:
    #zombies->plants
        turn+=1
        #zombie movement
        for i in range(len(lane_1)):
            if "z" in lane_1[i].lower() or "X" in lane_1[i]:
                if i==14:
                    #if a plant isnt in front of a zombie on the 15th tile
                    #speed zomb 14 func
                    if lane_1[i]=="|Z=":
                        if lane_1[i-2]=="▯":
                            if "🌟" in lane_1[i-1] or "❥" in lane_1[i-1]:
                                lane_1[i]="|▯"
                                temp_proj_1=lane_1[i-1]
                                temp_proj_1=temp_proj_1.translate(star_begone)
                                temp_proj_1=temp_proj_1.translate(heart_proj_begone)
                                if temp_proj_1.strip()=="":
                                    lane_1[i-1]="▯"
                                else:
                                    lane_1[i-1]=temp_proj_1.strip()
                            elif lane_1[i-1]=="▯":
                                lane_1[i-2]="Z="
                                lane_1[i]="|▯"
                            else:
                                lane_1[i-1]="Z="
                                lane_1[i]="|▯"
                        elif "🌟" in lane_1[i-2] or "❥" in lane_1[i-2]:
                            lane_1[i]="|▯"
                            temp_proj_1=lane_1[i-2]
                            temp_proj_1=temp_proj_1.translate(star_begone)
                            temp_proj_1=temp_proj_1.translate(heart_proj_begone)
                            if temp_proj_1.strip()=="":
                                lane_1[i-2]="▯"
                            else:
                                lane_1[i-2]=temp_proj_1.strip()
                        elif "z" in lane_1[i-2].strip() or lane_1[i-2]=="X":
                            if lane_1[i-1]=="▯":
                                lane_1[i-1]="Z="
                                lane_1[i]="|▯"
                            elif "z" in lane_1[i-1] or lane_1[i-1]=="X":
                                lane_1[i-1]=lane_1[i-1]
                            else:
                                lane_1[i-1]="▯"
                        else:
                            if lane_1[i-1]=="▯":
                                lane_1[i-1]="Z="
                                lane_1[i]="|▯"
                                lane_1[i-2]="▯"
                            elif "🌟" in lane_1[i-1] or "❥" in lane_1[i-1]:
                                lane_1[i]="|▯"
                                temp_proj_1=lane_1[i-1]
                                temp_proj_1=temp_proj_1.translate(star_begone)
                                temp_proj_1=temp_proj_1.translate(heart_proj_begone)
                                if temp_proj_1.strip()=="":
                                    lane_1[i-1]="▯"
                                else:
                                    lane_1[i-1]=temp_proj_1.strip()
                            elif "z" in lane_1[i-1].lower() or lane_1[i-1]=="X":
                                lane_1[i-1]=lane_1[i-1]
                            else:
                                lane_1[i-1]="▯"
                    #speed zomb 14 func ^^^
                    elif lane_1[i-1]=="▯":
                        lane_1[13]=lane_1[14].translate(line_begone).strip()
                        lane_1[14]="|▯"
                    elif "🌟" in lane_1[13] or "❥" in lane_1[13]:
                        if "[" in lane_1[14]:
                            lane_1[13]="Z"
                            lane_1[14]="|▯"
                        elif lane_1[14]=="|Bz":
                            lane_1[13]="bz"
                            lane_1[14]="|▯"
                        elif lane_1[14]=="|X" and "🌟" in lane_1[13]:
                            lane_1[13]="X"
                            lane_1[14]="|▯"
                        else:
                            lane_1[14]="|▯"
                        temp_proj_1=lane_1[13]
                        temp_proj_1=temp_proj_1.translate(star_begone)
                        temp_proj_1=temp_proj_1.translate(heart_proj_begone)
                        if temp_proj_1.strip()=="":
                            lane_1[13]="▯"
                        else:
                            lane_1[13]=temp_proj_1.strip()
                    elif "z" in lane_1[i-1].lower() or lane_1[i-1]=="X":
                        lane_1[i-1]=lane_1[i-1]
                    else:
                        if "z" in lane_1[14]:
                            lane_1[13]=lane_1[14].translate(line_begone).strip()
                            lane_1[14]=="|▯"
                        else:
                            lane_1[13]="▯"

                elif i==0:
                    #end game
                    lane_1[0]=random.choice(zom_win_list)+lane_1[0]
                    if pIn!="end":
                        pIn="end"
                        print("")
                        print("---The Zombies have eaten your brainz---")
                        print("")
                        print(f"Survived until turn {turn-1}.")
                else:
                    #speed zomb func
                    if "Z=" in lane_1[i+1] and lane_1[i-1]=="▯":
                        lane_1[i-1]="Z="
                        if i==13:
                            lane_1[i+1]="|▯"
                        else:
                            lane_1[i+1]="▯"
                    if lane_1[i]=="Z=":
                        if i-2<0:
                            if "🌟" in lane_1[i-1] or "❥" in lane_1[i-1]:
                                lane_1[i]="▯"
                                temp_proj_1=lane_1[i-1]
                                temp_proj_1=temp_proj_1.translate(star_begone)
                                temp_proj_1=temp_proj_1.translate(heart_proj_begone)
                                if temp_proj_1.strip()=="":
                                    lane_1[i-1]="▯"
                                else:
                                    lane_1[i-1]=temp_proj_1.strip()
                            elif lane_1[i-1]=="▯":
                                lane_1[i-1]="Z="
                                lane_1[i]="▯"
                        else:
                            if lane_1[i-2]=="▯":
                                if "🌟" in lane_1[i-1] or "❥" in lane_1[i-1]:
                                    lane_1[i]="▯"
                                    temp_proj_1=lane_1[i-1]
                                    temp_proj_1=temp_proj_1.translate(star_begone)
                                    temp_proj_1=temp_proj_1.translate(heart_proj_begone)
                                    if temp_proj_1.strip()=="":
                                        lane_1[i-1]="▯"
                                    else:
                                        lane_1[i-1]=temp_proj_1.strip()
                                elif lane_1[i-1]=="▯":
                                    lane_1[i-2]="Z="
                                    lane_1[i]="▯"
                                else:
                                    lane_1[i-1]="Z="
                                    lane_1[i]="▯"
                            elif "🌟" in lane_1[i-2] or "❥" in lane_1[i-2]:
                                    lane_1[i]="▯"
                                    temp_proj_1=lane_1[i-2]
                                    temp_proj_1=temp_proj_1.translate(star_begone)
                                    temp_proj_1=temp_proj_1.translate(heart_proj_begone)
                                    if temp_proj_1.strip()=="":
                                        lane_1[i-2]="▯"
                                    else:
                                        lane_1[i-2]=temp_proj_1.strip()

                            elif "z" in lane_1[i-2].strip() or lane_1[i-2]=="X":
                                if lane_1[i-1]=="▯":
                                    lane_1[i-1]="Z="
                                    lane_1[i]="▯"
                                elif "z" in lane_1[i-1] or lane_1[i-1]=="X":
                                    lane_1[i-1]=lane_1[i-1]
                                else:
                                    lane_1[i-1]="▯"
                            else:
                                if lane_1[i-1]=="▯":
                                    lane_1[i-1]="Z="
                                    lane_1[i]="▯"
                                    lane_1[i-2]="▯"
                                elif "🌟" in lane_1[i-1] or "❥" in lane_1[i-1]:
                                    lane_1[i]="▯"
                                    temp_proj_1=lane_1[i-1]
                                    temp_proj_1=temp_proj_1.translate(star_begone)
                                    temp_proj_1=temp_proj_1.translate(heart_proj_begone)
                                    if temp_proj_1.strip()=="":
                                        lane_1[i-1]="▯"
                                    else:
                                        lane_1[i-1]=temp_proj_1.strip()
                                elif "z" in lane_1[i-1].lower() or lane_1[i-1]=="X":
                                    lane_1[i-1]=lane_1[i-1]
                                else:
                                    lane_1[i-1]="▯"
                        #speed zomb func ^^^
                    else:
                        if lane_1[i-1]=="▯":
                            lane_1[i-1]=lane_1[i]
                            lane_1[i]="▯"
                        elif "🌟" in lane_1[i-1] or "❥" in lane_1[i-1]:
                            if "[" in lane_1[i]:
                                lane_1[i-1]="Z"
                                lane_1[i]="▯"
                            elif lane_1[i]=="bz":
                                lane_1[i-1]=="z"
                                lane_1[i]="▯"
                            elif lane_1[i]=="Bz":
                                lane_1[i-1]="bz"
                                lane_1[i]="▯"
                            elif lane_1[i]=="X" and "🌟" in lane_1[i-1]:
                                lane_1[i-1]="X"
                                lane_1[i]="▯"
                            else:
                                lane_1[i]="▯"
                            temp_proj_1=lane_1[i-1]
                            temp_proj_1=temp_proj_1.translate(star_begone)
                            temp_proj_1=temp_proj_1.translate(heart_proj_begone)
                            if temp_proj_1.strip()=="":
                                lane_1[i-1]="▯"
                            else:
                                lane_1[i-1]=temp_proj_1.strip()
                        elif "z" in lane_1[i-1].lower() or lane_1[i-1]=="X":
                            lane_1[i-1]=lane_1[i-1]
                        else:
                            if "z" in lane_1[i]:
                                lane_1[i-1]=lane_1[i]
                                lane_1[i]="▯"
                            else:
                                lane_1[i-1]="▯"
        for i in range(len(lane_2)):
            if "z" in lane_2[i].lower() or "X" in lane_2[i]:
                if i==14:
                    #if a plant isnt in front of a zombie on the 15th tile
                    #speed zomb 14 func
                    if lane_2[i]=="|Z=":
                        if lane_2[i-2]=="▯":
                            if "🌟" in lane_2[i-1] or "❥" in lane_2[i-1]:
                                lane_2[i]="|▯"
                                temp_proj_2=lane_2[i-1]
                                temp_proj_2=temp_proj_2.translate(star_begone)
                                temp_proj_2=temp_proj_2.translate(heart_proj_begone)
                                if temp_proj_2.strip()=="":
                                    lane_2[i-1]="▯"
                                else:
                                    lane_2[i-1]=temp_proj_2.strip()
                            elif lane_2[i-1]=="▯":
                                lane_2[i-2]="Z="
                                lane_2[i]="|▯"
                            else:
                                lane_2[i-1]="Z="
                                lane_2[i]="|▯"
                        elif "🌟" in lane_2[i-2] or "❥" in lane_2[i-2]:
                            lane_2[i]="|▯"
                            temp_proj_2=lane_2[i-2]
                            temp_proj_2=temp_proj_2.translate(star_begone)
                            temp_proj_2=temp_proj_2.translate(heart_proj_begone)
                            if temp_proj_2.strip()=="":
                                lane_2[i-2]="▯"
                            else:
                                lane_2[i-2]=temp_proj_2.strip()
                        elif "z" in lane_2[i-2].strip() or lane_2[i-2]=="X":
                            if lane_2[i-1]=="▯":
                                lane_2[i-1]="Z="
                                lane_2[i]="|▯"
                            elif "z" in lane_2[i-1] or lane_2[i-1]=="X":
                                lane_2[i-1]=lane_2[i-1]
                            else:
                                lane_2[i-1]="▯"
                        else:
                            if lane_2[i-1]=="▯":
                                lane_2[i-1]="Z="
                                lane_2[i]="|▯"
                                lane_2[i-2]="▯"
                            elif "🌟" in lane_2[i-1] or "❥" in lane_2[i-1]:
                                lane_2[i]="|▯"
                                temp_proj_2=lane_2[i-1]
                                temp_proj_2=temp_proj_2.translate(star_begone)
                                temp_proj_2=temp_proj_2.translate(heart_proj_begone)
                                if temp_proj_2.strip()=="":
                                    lane_2[i-1]="▯"
                                else:
                                    lane_2[i-1]=temp_proj_2.strip()
                            elif "z" in lane_2[i-1].lower() or lane_2[i-1]=="X":
                                lane_2[i-1]=lane_2[i-1]
                            else:
                                lane_2[i-1]="▯"
                    #speed zomb 14 func ^^^
                    if lane_2[i-1]=="▯":
                        temp_zom_2=lane_2[14]
                        temp_zom_2=temp_zom_2.translate(line_begone)
                        lane_2[14]="|▯"
                        lane_2[13]=temp_zom_2.strip()
                    elif "🌟" in lane_2[13] or "❥" in lane_2[13]:
                        if "[" in lane_2[14]:
                            lane_2[13]="Z"
                            lane_2[14]="|▯"
                        elif lane_2[14]=="|Bz":
                            lane_2[13]="|bz"
                            lane_2[14]="|▯"
                        elif lane_2[14]=="|X" and "🌟" in lane_2[13]:
                            lane_2[13]="X"
                            lane_2[14]="|▯"
                        else:
                            lane_2[14]="|▯"
                        temp_proj_2=lane_2[13]
                        temp_proj_2=temp_proj_2.translate(star_begone)
                        temp_proj_2=temp_proj_2.translate(heart_proj_begone)
                        if temp_proj_2.strip()=="":
                            lane_2[13]="▯"
                        else:
                            lane_2[13]=temp_proj_3.strip()
                    elif "z" in lane_2[i-1].lower() or lane_2[i-1]=="X":
                        lane_2[i-1]=lane_2[i-1]
                    else:
                        if "z" in lane_2[14]:
                            lane_2[13]=lane_2[14].translate(line_begone).strip()
                            lane_2[14]="|▯"
                        else:
                            lane_2[13]="▯"

                elif i==0:
                    #end game
                    lane_2[0]=random.choice(zom_win_list)+lane_2[0]
                    if pIn!="end":
                        pIn="end"
                        print("")
                        print("---The Zombies have eaten your brainz---")
                        print("")
                        print(f"Survived until turn {turn-1}.")
                else:
                    #speed zomb func
                    if "Z=" in lane_2[i+1] and lane_2[i-1]=="▯":
                        lane_2[i-1]="Z="
                        if i==13:
                            lane_2[i+1]="|▯"
                        else:
                            lane_2[i+1]="▯"
                    if lane_2[i]=="Z=":
                        if i-2<0:
                            if "🌟" in lane_2[i-1] or "❥" in lane_2[i-1]:
                                lane_2[i]="▯"
                                temp_proj_2=lane_2[i-1]
                                temp_proj_2=temp_proj_2.translate(star_begone)
                                temp_proj_2=temp_proj_2.translate(heart_proj_begone)
                                if temp_proj_2.strip()=="":
                                    lane_2[i-1]="▯"
                                else:
                                    lane_2[i-1]=temp_proj_2.strip()
                            elif lane_2[i-1]=="▯":
                                lane_2[i-1]="Z="
                                lane_2[i]="▯"
                        else:
                            if lane_2[i-2]=="▯":
                                if "🌟" in lane_2[i-1] or "❥" in lane_2[i-1]:
                                    lane_2[i]="▯"
                                    temp_proj_2=lane_2[i-1]
                                    temp_proj_2=temp_proj_2.translate(star_begone)
                                    temp_proj_2=temp_proj_2.translate(heart_proj_begone)
                                    if temp_proj_2.strip()=="":
                                        lane_2[i-1]="▯"
                                    else:
                                        lane_2[i-1]=temp_proj_2.strip()
                                elif lane_2[i-1]=="▯":
                                    lane_2[i-2]="Z="
                                    lane_2[i]="▯"
                                else:
                                    lane_2[i-1]="Z="
                                    lane_2[i]="▯"
                            elif "🌟" in lane_2[i-2] or "❥" in lane_2[i-2]:
                                    lane_2[i]="▯"
                                    temp_proj_2=lane_2[i-2]
                                    temp_proj_2=temp_proj_2.translate(star_begone)
                                    temp_proj_2=temp_proj_2.translate(heart_proj_begone)
                                    if temp_proj_2.strip()=="":
                                        lane_2[i-2]="▯"
                                    else:
                                        lane_2[i-2]=temp_proj_2.strip()

                            elif "z" in lane_2[i-2].strip() or lane_2[i-2]=="X":
                                if lane_2[i-1]=="▯":
                                    lane_2[i-1]="Z="
                                    lane_2[i]="▯"
                                elif "z" in lane_2[i-1] or lane_2[i-1]=="X":
                                    lane_2[i-1]=lane_2[i-1]
                                else:
                                    lane_2[i-1]="▯"
                            else:
                                if lane_2[i-1]=="▯":
                                    lane_2[i-1]="Z="
                                    lane_2[i]="▯"
                                    lane_2[i-2]="▯"
                                elif "🌟" in lane_2[i-1] or "❥" in lane_2[i-1]:
                                    lane_2[i]="▯"
                                    temp_proj_2=lane_2[i-1]
                                    temp_proj_2=temp_proj_2.translate(star_begone)
                                    temp_proj_2=temp_proj_2.translate(heart_proj_begone)
                                    if temp_proj_2.strip()=="":
                                        lane_2[i-1]="▯"
                                    else:
                                        lane_2[i-1]=temp_proj_2.strip()
                                elif "z" in lane_2[i-1].lower() or lane_2[i-1]=="X":
                                    lane_2[i-1]=lane_2[i-1]
                                else:
                                    lane_2[i-1]="▯"
                        #speed zomb func ^^^
                    if lane_2[i-1]=="▯":
                        lane_2[i-1]=lane_2[i]
                        lane_2[i]="▯"
                    elif "🌟" in lane_2[i-1] or "❥" in lane_2[i-1]:
                        if "[" in lane_2[i]:
                            lane_2[i-1]="Z"
                            lane_2[i]="▯"
                        elif lane_2[i]=="bz":
                            lane_2[i-1]="z"
                            lane_2[i]="▯"
                        elif lane_2[i]=="Bz":
                            lane_2[i-1]="bz"
                            lane_2[1]="▯"
                        elif lane_2[i]=="X" and "🌟" in lane_2[i-1]:
                            lane_2[i-1]="X"
                            lane_2[i]="▯"
                        else:
                            lane_2[i]="▯"
                        temp_proj_2=lane_2[i-1]
                        temp_proj_2=temp_proj_2.translate(star_begone)
                        temp_proj_2=temp_proj_2.translate(heart_proj_begone)
                        if temp_proj_2.strip()=="":
                            lane_2[i-1]="▯"
                        else:
                            lane_2[i-1]=temp_proj_2.strip()
                    elif "z" in lane_2[i-1].lower() or lane_2[i-1]=="X":
                        lane_2[i-1]=lane_2[i-1]
                    else:
                        if "z" in lane_2[i]:
                            lane_2[i-1]=lane_2[i]
                        else:
                            lane_2[i-1]="▯"
        for i in range(len(lane_3)):
            if "z" in lane_3[i].lower() or "X" in lane_3[i]:
                if i==14:
                    #if a plant isnt in front of a zombie on the 15th tile
                    #speed zomb 14 func
                    if lane_3[i]=="|Z=":
                        if lane_3[i-2]=="▯":
                            if "🌟" in lane_3[i-1] or "❥" in lane_3[i-1]:
                                lane_3[i]="|▯"
                                temp_proj_3=lane_3[i-1]
                                temp_proj_3=temp_proj_3.translate(star_begone)
                                temp_proj_3=temp_proj_3.translate(heart_proj_begone)
                                if temp_proj_3.strip()=="":
                                    lane_3[i-1]="▯"
                                else:
                                    lane_3[i-1]=temp_proj_3.strip()
                            elif lane_3[i-1]=="▯":
                                lane_3[i-2]="Z="
                                lane_3[i]="|▯"
                            else:
                                lane_3[i-1]="Z="
                                lane_3[i]="|▯"
                        elif "🌟" in lane_3[i-2] or "❥" in lane_3[i-2]:
                            lane_3[i]="|▯"
                            temp_proj_3=lane_3[i-2]
                            temp_proj_3=temp_proj_3.translate(star_begone)
                            temp_proj_3=temp_proj_3.translate(heart_proj_begone)
                            if temp_proj_3.strip()=="":
                                lane_3[i-2]="▯"
                            else:
                                lane_3[i-2]=temp_proj_3.strip()
                        elif "z" in lane_3[i-2].strip() or lane_3[i-2]=="X":
                            if lane_3[i-1]=="▯":
                                lane_3[i-1]="Z="
                                lane_3[i]="|▯"
                            elif "z" in lane_3[i-1] or lane_3[i-1]=="X":
                                lane_3[i-1]=lane_3[i-1]
                            else:
                                lane_3[i-1]="▯"
                        else:
                            if lane_3[i-1]=="▯":
                                lane_3[i-1]="Z="
                                lane_3[i]="|▯"
                                lane_3[i-2]="▯"
                            elif "🌟" in lane_3[i-1] or "❥" in lane_3[i-1]:
                                lane_3[i]="|▯"
                                temp_proj_3=lane_3[i-1]
                                temp_proj_3=temp_proj_3.translate(star_begone)
                                temp_proj_3=temp_proj_3.translate(heart_proj_begone)
                                if temp_proj_3.strip()=="":
                                    lane_3[i-1]="▯"
                                else:
                                    lane_3[i-1]=temp_proj_3.strip()
                            elif "z" in lane_3[i-1].lower() or lane_3[i-1]=="X":
                                lane_3[i-1]=lane_3[i-1]
                            else:
                                lane_3[i-1]="▯"
                    #speed zomb 14 func ^^^
                    if lane_3[i-1]=="▯":
                        temp_zom_3=lane_3[14]
                        temp_zom_3=temp_zom_3.translate(line_begone)
                        lane_3[14]="|▯"
                        lane_3[13]=temp_zom_3.strip()
                    elif "🌟" in lane_3[13] or "❥" in lane_3[13]:
                        if "[" in lane_3[14]:
                            lane_3[13]="Z"
                            lane_3[14]="|▯"
                        elif lane_3[14]=="Bz":
                            lane_3[13]="bz"
                            lane_3[14]="|▯"
                        elif lane_3[14]=="|X" and "🌟" in lane_3[13]:
                            lane_3[13]="X"
                            lane_3[14]="|▯"
                        else:
                            lane_3[14]="|▯"
                        temp_proj_3=lane_3[13]
                        temp_proj_3=temp_proj_3.translate(star_begone)
                        temp_proj_3=temp_proj_3.translate(heart_proj_begone)
                        if temp_proj_3.strip()=="":
                            lane_3[13]="▯"
                        else:
                            lane_3[13]=temp_proj_3.strip()
                    elif "z" in lane_3[i-1].lower() or lane_3[i-1]=="X":
                        lane_3[i-1]=lane_3[i-1]
                    else:
                        if "z" in lane_3[14]:
                            lane_3[13]=lane_3[14].translate(line_begone).strip()
                        else:
                            lane_3[13]="▯"

                elif i==0:
                    #end game
                    lane_3[0]=random.choice(zom_win_list)+lane_3[0]
                    if pIn!="end":
                        pIn="end"
                        print("")
                        print("---The Zombies have eaten your brainz---")
                        print("")
                        print(f"Survived until turn {turn-1}.")
                else:
                    #speed zomb func
                    if "Z=" in lane_3[i+1] and lane_3[i-1]=="▯":
                        lane_3[i-1]="Z="
                        if i==13:
                            lane_3[i+1]="|▯"
                        else:
                            lane_3[i+1]="▯"
                    if lane_3[i]=="Z=":
                        if i-2<0:
                            if "🌟" in lane_3[i-1] or "❥" in lane_3[i-1]:
                                lane_3[i]="▯"
                                temp_proj_3=lane_3[i-1]
                                temp_proj_3=temp_proj_3.translate(star_begone)
                                temp_proj_3=temp_proj_3.translate(heart_proj_begone)
                                if temp_proj_3.strip()=="":
                                    lane_3[i-1]="▯"
                                else:
                                    lane_3[i-1]=temp_proj_3.strip()
                            elif lane_3[i-1]=="▯":
                                lane_3[i-1]="Z="
                                lane_3[i]="▯"
                        else:
                            if lane_3[i-2]=="▯":
                                if "🌟" in lane_3[i-1] or "❥" in lane_3[i-1]:
                                    lane_3[i]="▯"
                                    temp_proj_3=lane_3[i-1]
                                    temp_proj_3=temp_proj_3.translate(star_begone)
                                    temp_proj_3=temp_proj_3.translate(heart_proj_begone)
                                    if temp_proj_3.strip()=="":
                                        lane_3[i-1]="▯"
                                    else:
                                        lane_3[i-1]=temp_proj_3.strip()
                                elif lane_3[i-1]=="▯":
                                    lane_3[i-2]="Z="
                                    lane_3[i]="▯"
                                else:
                                    lane_3[i-1]="Z="
                                    lane_3[i]="▯"
                            elif "🌟" in lane_3[i-2] or "❥" in lane_3[i-2]:
                                    lane_3[i]="▯"
                                    temp_proj_3=lane_3[i-2]
                                    temp_proj_3=temp_proj_3.translate(star_begone)
                                    temp_proj_3=temp_proj_3.translate(heart_proj_begone)
                                    if temp_proj_3.strip()=="":
                                        lane_3[i-2]="▯"
                                    else:
                                        lane_3[i-2]=temp_proj_3.strip()

                            elif "z" in lane_3[i-2].strip() or lane_3[i-2]=="X":
                                if lane_3[i-1]=="▯":
                                    lane_3[i-1]="Z="
                                    lane_3[i]="▯"
                                elif "z" in lane_3[i-1] or lane_3[i-1]=="X":
                                    lane_3[i-1]=lane_3[i-1]
                                else:
                                    lane_3[i-1]="▯"
                            else:
                                if lane_3[i-1]=="▯":
                                    lane_3[i-1]="Z="
                                    lane_3[i]="▯"
                                    lane_3[i-2]="▯"
                                elif "🌟" in lane_3[i-1] or "❥" in lane_3[i-1]:
                                    lane_3[i]="▯"
                                    temp_proj_3=lane_3[i-1]
                                    temp_proj_3=temp_proj_3.translate(star_begone)
                                    temp_proj_3=temp_proj_3.translate(heart_proj_begone)
                                    if temp_proj_3.strip()=="":
                                        lane_3[i-1]="▯"
                                    else:
                                        lane_3[i-1]=temp_proj_3.strip()
                                elif "z" in lane_3[i-1].lower() or lane_3[i-1]=="X":
                                    lane_3[i-1]=lane_3[i-1]
                                else:
                                    lane_3[i-1]="▯"
                    #speed zomb func ^^^
                    if lane_3[i-1]=="▯":
                        lane_3[i-1]=lane_3[i]
                        lane_3[i]="▯"
                    elif "🌟" in lane_3[i-1] or "❥" in lane_3[i-1]:
                        if "[" in lane_3[i]:
                            lane_3[i-1]="Z"
                            lane_3[i]="▯"
                        elif lane_3[i]=="bz":
                            lane_3[i-1]="z"
                            lane_3[i]="▯"
                        elif lane_3[i]=="Bz":
                            lane_3[i-1]="bz"
                            lane_3[i]="▯"
                        elif lane_3[i]=="X" and "🌟" in lane_3[i-1]:
                            lane_3[i-1]="X"
                            lane_3[i]="▯"
                        else:
                            lane_3[i]="▯"
                        temp_proj_3=lane_3[i-1]
                        temp_proj_3=temp_proj_3.translate(star_begone)
                        temp_proj_3=temp_proj_3.translate(heart_proj_begone)
                        if temp_proj_3.strip()=="":
                            lane_3[i-1]="▯"
                        else:
                            lane_3[i-1]=temp_proj_3.strip()
                    elif "z" in lane_3[i-1].lower() or lane_3[i-1]=="X":
                        lane_3[i-1]=lane_3[i-1]
                    else:
                        if "z" in lane_3[i]:
                            lane_3[i-1]=lane_3[i]
                            lane_3[i]="▯"
                        else:
                         lane_3[i-1]="▯"
        for i in range(len(lane_4)):
            if "z" in lane_4[i].lower() or "X" in lane_4[i]:
                if i==14:
                    #if a plant isnt in front of a zombie on the 15th tile
                    #speed zomb 14 func
                    if lane_4[i]=="|Z=":
                        if lane_4[i-2]=="▯":
                            if "🌟" in lane_4[i-1] or "❥" in lane_4[i-1]:
                                lane_4[i]="|▯"
                                temp_proj_4=lane_4[i-1]
                                temp_proj_4=temp_proj_4.translate(star_begone)
                                temp_proj_4=temp_proj_4.translate(heart_proj_begone)
                                if temp_proj_4.strip()=="":
                                    lane_4[i-1]="▯"
                                else:
                                    lane_4[i-1]=temp_proj_4.strip()
                            elif lane_4[i-1]=="▯":
                                lane_4[i-2]="Z="
                                lane_4[i]="|▯"
                            else:
                                lane_4[i-1]="Z="
                                lane_4[i]="|▯"
                        elif "🌟" in lane_4[i-2] or "❥" in lane_4[i-2]:
                            lane_4[i]="|▯"
                            temp_proj_4=lane_4[i-2]
                            temp_proj_4=temp_proj_4.translate(star_begone)
                            temp_proj_4=temp_proj_4.translate(heart_proj_begone)
                            if temp_proj_4.strip()=="":
                                lane_4[i-2]="▯"
                            else:
                                lane_4[i-2]=temp_proj_4.strip()
                        elif "z" in lane_4[i-2].strip() or lane_4[i-2]=="X":
                            if lane_4[i-1]=="▯":
                                lane_4[i-1]="Z="
                                lane_4[i]="|▯"
                            elif "z" in lane_4[i-1] or lane_4[i-1]=="X":
                                lane_4[i-1]=lane_4[i-1]
                            else:
                                lane_4[i-1]="▯"
                        else:
                            if lane_4[i-1]=="▯":
                                lane_4[i-1]="Z="
                                lane_4[i]="|▯"
                                lane_4[i-2]="▯"
                            elif "🌟" in lane_4[i-1] or "❥" in lane_4[i-1]:
                                lane_4[i]="|▯"
                                temp_proj_4=lane_4[i-1]
                                temp_proj_4=temp_proj_4.translate(star_begone)
                                temp_proj_4=temp_proj_4.translate(heart_proj_begone)
                                if temp_proj_4.strip()=="":
                                    lane_4[i-1]="▯"
                                else:
                                    lane_4[i-1]=temp_proj_4.strip()
                            elif "z" in lane_4[i-1].lower() or lane_4[i-1]=="X":
                                lane_4[i-1]=lane_4[i-1]
                            else:
                                lane_4[i-1]="▯"
                    #speed zomb 14 func ^^^
                    if lane_4[i-1]=="▯":
                        temp_zom_4=lane_4[14]
                        temp_zom_4=temp_zom_4.translate(line_begone)
                        lane_4[14]="|▯"
                        lane_4[13]=temp_zom_4.strip()
                    elif "🌟" in lane_4[13] or "❥" in lane_4[13]:
                        if "[" in lane_4[14]:
                            lane_4[13]="Z"
                            lane_4[14]="|▯"
                        elif lane_4[14]=="|Bz":
                            lane_3[13]="bz"
                            lane_3[14]="|▯"
                        elif lane_4[14]=="|X" and "🌟" in lane_4[13]:
                            lane_4[13]="X"
                            lane_4[14]="|▯"
                        else:
                            lane_4[14]="|▯"
                        temp_proj_4=lane_4[13]
                        temp_proj_4=temp_proj_4.translate(star_begone)
                        temp_proj_4=temp_proj_4.translate(heart_proj_begone)
                        if temp_proj_4.strip()=="":
                            lane_4[13]="▯"
                        else:
                            lane_4[13]=temp_proj_4.strip()
                    elif "z" in lane_4[i-1].lower() or lane_4[i-1]=="X":
                        lane_4[i-1]=lane_4[i-1]
                    else:
                        if "z" in lane_4[14]:
                            lane_4[13]=lane_4[14].translate(line_begone).strip()
                            lane_4[14]="|▯"
                        else:
                            lane_4[13]="▯"

                elif i==0:
                    #end game
                    lane_4[0]=random.choice(zom_win_list)+lane_4[0]
                    if pIn!="end":
                        pIn="end"
                        print("")
                        print("---The Zombies have eaten your brainz---")
                        print("")
                        print(f"Survived until turn {turn-1}.")
                else:
                    #speed zomb func
                    if "Z=" in lane_4[i+1] and lane_4[i-1]=="▯":
                        lane_4[i-1]="Z="
                        if i==13:
                            lane_4[i+1]="|▯"
                        else:
                            lane_4[i+1]="▯"
                    if lane_4[i]=="Z=":
                        if i-2<0:
                            if "🌟" in lane_4[i-1] or "❥" in lane_4[i-1]:
                                lane_4[i]="▯"
                                temp_proj_4=lane_4[i-1]
                                temp_proj_4=temp_proj_4.translate(star_begone)
                                temp_proj_4=temp_proj_4.translate(heart_proj_begone)
                                if temp_proj_4.strip()=="":
                                    lane_4[i-1]="▯"
                                else:
                                    lane_4[i-1]=temp_proj_4.strip()
                            elif lane_4[i-1]=="▯":
                                lane_4[i-1]="Z="
                                lane_4[i]="▯"
                        else:
                            if lane_4[i-2]=="▯":
                                if "🌟" in lane_4[i-1] or "❥" in lane_4[i-1]:
                                    lane_4[i]="▯"
                                    temp_proj_4=lane_4[i-1]
                                    temp_proj_4=temp_proj_4.translate(star_begone)
                                    temp_proj_4=temp_proj_4.translate(heart_proj_begone)
                                    if temp_proj_4.strip()=="":
                                        lane_4[i-1]="▯"
                                    else:
                                        lane_4[i-1]=temp_proj_4.strip()
                                elif lane_4[i-1]=="▯":
                                    lane_4[i-2]="Z="
                                    lane_4[i]="▯"
                                else:
                                    lane_4[i-1]="Z="
                                    lane_4[i]="▯"
                            elif "🌟" in lane_4[i-2] or "❥" in lane_4[i-2]:
                                    lane_4[i]="▯"
                                    temp_proj_4=lane_4[i-2]
                                    temp_proj_4=temp_proj_4.translate(star_begone)
                                    temp_proj_4=temp_proj_4.translate(heart_proj_begone)
                                    if temp_proj_4.strip()=="":
                                        lane_4[i-2]="▯"
                                    else:
                                        lane_4[i-2]=temp_proj_4.strip()

                            elif "z" in lane_4[i-2].strip() or lane_4[i-2]=="X":
                                if lane_4[i-1]=="▯":
                                    lane_4[i-1]="Z="
                                    lane_4[i]="▯"
                                elif "z" in lane_4[i-1] or lane_4[i-1]=="X":
                                    lane_4[i-1]=lane_4[i-1]
                                else:
                                    lane_4[i-1]="▯"
                            else:
                                if lane_4[i-1]=="▯":
                                    lane_4[i-1]="Z="
                                    lane_4[i]="▯"
                                    lane_4[i-2]="▯"
                                elif "🌟" in lane_4[i-1] or "❥" in lane_4[i-1]:
                                    lane_4[i]="▯"
                                    temp_proj_4=lane_4[i-1]
                                    temp_proj_4=temp_proj_4.translate(star_begone)
                                    temp_proj_4=temp_proj_4.translate(heart_proj_begone)
                                    if temp_proj_4.strip()=="":
                                        lane_4[i-1]="▯"
                                    else:
                                        lane_4[i-1]=temp_proj_4.strip()
                                elif "z" in lane_4[i-1].lower() or lane_4[i-1]=="X":
                                    lane_4[i-1]=lane_4[i-1]
                                else:
                                    lane_4[i-1]="▯"
                        #speed zomb func ^^^
                    if lane_4[i-1]=="▯":
                        lane_4[i-1]=lane_4[i]
                        lane_4[i]="▯"
                    elif "🌟" in lane_4[i-1] or "❥" in lane_4[i-1]:
                        if "[" in lane_4[i]:
                            lane_4[i-1]="Z"
                            lane_4[i]="▯"
                        elif lane_4[i]=="bz":
                            lane_4[i-1]="z"
                            lane_4[i]="▯"
                        elif lane_4[i]=="Bz":
                            lane_4[i-1]="bz"
                            lane_4[i]="▯"
                        elif lane_4[i]=="X" and "🌟" in lane_4[i-1]:
                            lane_4[i-1]="X"
                            lane_4[i]="▯"
                        else:
                            lane_4[i]="▯"
                        temp_proj_4=lane_4[i-1]
                        temp_proj_4=temp_proj_4.translate(star_begone)
                        temp_proj_4=temp_proj_4.translate(heart_proj_begone)
                        if temp_proj_4.strip()=="":
                            lane_4[i-1]="▯"
                        else:
                            lane_4[i-1]=temp_proj_4.strip()
                    elif "z" in lane_4[i-1].lower() or lane_4[i-1]=="X":
                        lane_4[i-1]=lane_4[i-1]
                    else:
                        if "z" in lane_4[i]:
                            lane_4[i-1]=lane_4[i]
                            lane_4[i]="▯"
                        else:
                            lane_4[i-1]="▯"
        for i in range(len(lane_5)):
            if "z" in lane_5[i].lower() or "X" in lane_5[i]:
                if i==14:
                    #if a plant isnt in front of a zombie on the 15th tile
                    #speed zomb 14 func
                    if lane_5[i]=="|Z=":
                        if lane_5[i-2]=="▯":
                            if "🌟" in lane_5[i-1] or "❥" in lane_5[i-1]:
                                lane_5[i]="|▯"
                                temp_proj_5=lane_5[i-1]
                                temp_proj_5=temp_proj_5.translate(star_begone)
                                temp_proj_5=temp_proj_5.translate(heart_proj_begone)
                                if temp_proj_5.strip()=="":
                                    lane_5[i-1]="▯"
                                else:
                                    lane_5[i-1]=temp_proj_5.strip()
                            elif lane_5[i-1]=="▯":
                                lane_5[i-2]="Z="
                                lane_5[i]="|▯"
                            else:
                                lane_5[i-1]="Z="
                                lane_5[i]="|▯"
                        elif "🌟" in lane_5[i-2] or "❥" in lane_5[i-2]:
                            lane_5[i]="|▯"
                            temp_proj_5=lane_5[i-2]
                            temp_proj_5=temp_proj_5.translate(star_begone)
                            temp_proj_5=temp_proj_5.translate(heart_proj_begone)
                            if temp_proj_5.strip()=="":
                                lane_5[i-2]="▯"
                            else:
                                lane_5[i-2]=temp_proj_5.strip()
                        elif "z" in lane_5[i-2].strip() or lane_5[i-2]=="X":
                            if lane_5[i-1]=="▯":
                                lane_5[i-1]="Z="
                                lane_5[i]="|▯"
                            elif "z" in lane_5[i-1] or lane_5[i-1]=="X":
                                lane_5[i-1]=lane_5[i-1]
                            else:
                                lane_5[i-1]="▯"
                        else:
                            if lane_5[i-1]=="▯":
                                lane_5[i-1]="Z="
                                lane_5[i]="|▯"
                                lane_5[i-2]="▯"
                            elif "🌟" in lane_5[i-1] or "❥" in lane_5[i-1]:
                                lane_5[i]="|▯"
                                temp_proj_5=lane_5[i-1]
                                temp_proj_5=temp_proj_5.translate(star_begone)
                                temp_proj_5=temp_proj_5.translate(heart_proj_begone)
                                if temp_proj_5.strip()=="":
                                    lane_5[i-1]="▯"
                                else:
                                    lane_5[i-1]=temp_proj_5.strip()
                            elif "z" in lane_5[i-1].lower() or lane_5[i-1]=="X":
                                lane_5[i-1]=lane_5[i-1]
                            else:
                                lane_5[i-1]="▯"
                    #speed zomb 14 func ^^^
                    if lane_5[i-1]=="▯":
                        temp_zom_5=lane_5[14]
                        temp_zom_5=temp_zom_5.translate(line_begone)
                        lane_5[14]="|▯"
                        lane_5[13]=temp_zom_5.strip()
                    elif "🌟" in lane_5[13] or "❥" in lane_5[13]:
                        if "[" in lane_5[14]:
                            lane_5[13]="Z"
                            lane_5[14]="|▯"
                        elif lane_5[14]=="|Bz":
                            lane_5[13]="bz"
                            lane_5[14]="|▯"
                        elif lane_5[14]=="|X" and "🌟" in lane_5[13]:
                            lane_5[13]="X"
                            lane_5[14]="|▯"
                        else:
                            lane_5[14]="|▯"
                        temp_proj_5=lane_5[13]
                        temp_proj_5=temp_proj_5.translate(star_begone)
                        temp_proj_5=temp_proj_5.translate(heart_proj_begone)
                        if temp_proj_5.strip()=="":
                            lane_5[13]="▯"
                        else:
                            lane_5[13]=temp_proj_5.strip()
                    elif "z" in lane_5[i-1].lower() or lane_5[i-1]=="X":
                        lane_5[i-1]=lane_5[i-1]
                    else:
                        if "z" in lane_5[14]:
                            lane_5[13]=lane_5[14].translate(line_begone).strip()
                            lane_5[14]="|▯"
                        else:
                            lane_5[13]="▯"

                elif i==0:
                    #end game
                    lane_5[0]=random.choice(zom_win_list)+lane_5[0]
                    if pIn!="end":
                        pIn="end"
                        print("")
                        print("---The Zombies have eaten your brainz---")
                        print("")
                        print(f"Survived until turn {turn-1}.")
                else:
                    #speed zomb func
                    if "Z=" in lane_5[i+1] and lane_5[i-1]=="▯":
                        lane_5[i-1]="Z="
                        if i==13:
                            lane_5[i+1]="|▯"
                        else:
                            lane_5[i+1]="▯"
                    if lane_5[i]=="Z=":
                        if i-2<0:
                            if "🌟" in lane_5[i-1] or "❥" in lane_5[i-1]:
                                lane_5[i]="▯"
                                temp_proj_5=lane_5[i-1]
                                temp_proj_5=temp_proj_5.translate(star_begone)
                                temp_proj_5=temp_proj_5.translate(heart_proj_begone)
                                if temp_proj_5.strip()=="":
                                    lane_5[i-1]="▯"
                                else:
                                    lane_5[i-1]=temp_proj_5.strip()
                            elif lane_5[i-1]=="▯":
                                lane_5[i-1]="Z="
                                lane_5[i]="▯"
                        else:
                            if lane_5[i-2]=="▯":
                                if "🌟" in lane_5[i-1] or "❥" in lane_5[i-1]:
                                    lane_5[i]="▯"
                                    temp_proj_5=lane_5[i-1]
                                    temp_proj_5=temp_proj_5.translate(star_begone)
                                    temp_proj_5=temp_proj_5.translate(heart_proj_begone)
                                    if temp_proj_5.strip()=="":
                                        lane_5[i-1]="▯"
                                    else:
                                        lane_5[i-1]=temp_proj_5.strip()
                                elif lane_5[i-1]=="▯":
                                    lane_5[i-2]="Z="
                                    lane_5[i]="▯"
                                else:
                                    lane_5[i-1]="Z="
                                    lane_5[i]="▯"
                            elif "🌟" in lane_5[i-2] or "❥" in lane_5[i-2]:
                                    lane_5[i]="▯"
                                    temp_proj_5=lane_5[i-2]
                                    temp_proj_5=temp_proj_5.translate(star_begone)
                                    temp_proj_5=temp_proj_5.translate(heart_proj_begone)
                                    if temp_proj_5.strip()=="":
                                        lane_5[i-2]="▯"
                                    else:
                                        lane_5[i-2]=temp_proj_5.strip()


                            elif "z" in lane_5[i-2].strip() or lane_5[i-2]=="X":
                                if lane_5[i-1]=="▯":
                                    lane_5[i-1]="Z="
                                    lane_5[i]="▯"
                                elif "z" in lane_5[i-1] or lane_5[i-1]=="X":
                                    lane_5[i-1]=lane_5[i-1]
                                else:
                                    lane_5[i-1]="▯"
                            else:
                                if lane_5[i-1]=="▯":
                                    lane_5[i-1]="Z="
                                    lane_5[i]="▯"
                                    lane_5[i-2]="▯"
                                elif "🌟" in lane_5[i-1] or "❥" in lane_5[i-1]:
                                    lane_5[i]="▯"
                                    temp_proj_5=lane_5[i-1]
                                    temp_proj_5=temp_proj_5.translate(star_begone)
                                    temp_proj_5=temp_proj_5.translate(heart_proj_begone)
                                    if temp_proj_5.strip()=="":
                                        lane_5[i-1]="▯"
                                    else:
                                        lane_5[i-1]=temp_proj_5.strip()
                                elif "z" in lane_5[i-1].lower() or lane_5[i-1]=="X":
                                    lane_5[i-1]=lane_5[i-1]
                                else:
                                    lane_5[i-1]="▯"
                        #speed zomb func ^^^
                    if lane_5[i-1]=="▯":
                        lane_5[i-1]=lane_5[i]
                        lane_5[i]="▯"
                    elif "🌟" in lane_5[i-1] or "❥" in lane_5[i-1]:
                        if "[" in lane_5[i]:
                            lane_5[i-1]="Z"
                            lane_5[i]="▯"
                        elif lane_5[i]=="bz":
                            lane_5[i-1]="z"
                            lane_5[i]="▯"
                        elif lane_5[i]=="Bz":
                            lane_5[i-1]="bz"
                            lane_5[i]="▯"
                        elif lane_5[i]=="X" and "🌟" in lane_5[i-1]:
                            lane_5[i-1]="X"
                            lane_5[i]="▯"
                        else:
                            lane_5[i]="▯"
                        temp_proj_5=lane_5[i-1]
                        temp_proj_5=temp_proj_5.translate(star_begone)
                        temp_proj_5=temp_proj_5.translate(heart_proj_begone)
                        if temp_proj_5.strip()=="":
                            lane_5[i-1]="▯"
                        else:
                            lane_5[i-1]=temp_proj_5.strip()
                    elif "z" in lane_5[i-1].lower() or lane_5[i-1]=="X":
                        lane_5[i-1]=lane_5[i-1]
                    else:
                        if "z" in lane_5[i]:
                            lane_5[i-1]=lane_5[i]
                            lane_5[i]="▯"
                        else:
                            lane_5[i-1]="▯"
        #zombie spawning
        if turn==2:
            lane_3[14]="|Z"
        elif turn<23 and turn>2:
            #1-4 nothing
            #5 first lane Z, 6 second lane Z, 7 third lane Z, 8 fourth lane Z, 9 fifth lane Z
            early_zom_spawn=random.randint(1,18)
            if early_zom_spawn==1:
                lane_1[14]="|Z"
            elif early_zom_spawn==2:
                lane_2[14]="|Z"
            elif early_zom_spawn==3:
                lane_3[14]="|Z"
            elif early_zom_spawn==4:
                lane_4[14]="|Z"
            elif early_zom_spawn==5:
                lane_5[14]="|Z"
        elif turn==25:
            #wave #1 in action
            #introduces shielded zombies
            lane_1[14]="|Z"
            lane_2[14]="|[Z"
            lane_3[14]="|Z"
            lane_4[14]="|[Z"
            lane_5[14]="|Z"
        elif turn==26:
            lane_1[14]="|Z"
            lane_2[14]="|Z"
            lane_3[14]="|Z"
            lane_4[14]="|Z"
            lane_5[14]="|Z"
        elif turn<39 and turn>26:
            snd_zom_spawn=random.randint(1,35)
            if snd_zom_spawn<=3:
                lane_1[14]="|Z"
            elif snd_zom_spawn<=6:
                lane_2[14]="|Z"
            elif snd_zom_spawn<=9:
                lane_3[14]="|Z"
            elif snd_zom_spawn<=12:
                lane_4[14]="|Z"
            elif snd_zom_spawn<=15:
                lane_5[14]="|Z"
            elif snd_zom_spawn==16:
                lane_1[14]="|[Z"
            elif snd_zom_spawn==17:
                lane_2[14]="|[Z"
            elif snd_zom_spawn==18:
                lane_3[14]="|[Z"
            elif snd_zom_spawn==19:
                lane_4[14]="|[Z"
            elif snd_zom_spawn==20:
                lane_5[14]="|[Z"
            elif snd_zom_spawn==21:
                lane_1[14]="|Z"
                if random.randint(1,4)==1:
                    lane_3[14]="|[Z"
                else:
                    lane_3[14]="|Z"
            elif snd_zom_spawn==22:
                lane_2[14]="|Z"
                if random.randint(1,4)==1:
                    lane_4[14]="|[Z"
                else:
                    lane_4[14]="|Z"
            elif snd_zom_spawn==23:
                lane_3[14]="|Z"
                if random.randint(1,4)==1:
                    lane_5[14]="|[Z"
                else:
                    lane_5[14]="|Z"
            elif snd_zom_spawn==24:
                lane_4[14]="|Z"
                if random.randint(1,4)==1:
                    lane_1[14]="|[Z"
                else:
                    lane_1[14]="|Z"
            elif snd_zom_spawn==25:
                lane_5[14]="|Z"
                if random.randint(1,4)==1:
                    lane_2[14]="|[Z"
                else:
                    lane_2[14]="|Z"
        elif turn==40:
            lane_1[14]="|[Z"
            lane_2[14]="|X"
            lane_3[14]="|X"
            lane_4[14]="|X"
            lane_5[14]="|[Z"
        elif turn==41:
            lane_1[14]="|X"
            lane_2[14]="|[Z"
            lane_3[14]="|[Z"
            lane_4[14]="|[Z"
            lane_5[14]="|X"
        elif turn==42:
            lane_1[14]="|Z="
            lane_2[14]="|[Z"
            lane_3[14]="|Z="
            lane_4[14]="|[Z"
            lane_5[14]="|Z="
        elif turn<59 and turn>42:
            trd_zom_spawn=random.randint(1,21)
            if trd_zom_spawn==1:
                lane_1[14]="|Z"
                tzvs=random.randint(1,5)
                if tzvs==1:
                    lane_2[14]="|X"
                elif tzvs==2:
                    lane_3[14]="|X"
                elif tzvs==3:
                    lane_4[14]="|X"
                elif tzvs==4:
                    lane_5[14]="|X"
            elif trd_zom_spawn==2:
                lane_2[14]="|Z"
                tzvs=random.randint(1,5)
                if tzvs==1:
                    lane_1[14]="|X"
                elif tzvs==2:
                    lane_3[14]="|X"
                elif tzvs==3:
                    lane_4[14]="|X"
                elif tzvs==4:
                    lane_5[14]="|X"
            elif trd_zom_spawn==3:
                lane_3[14]="|Z"
                tzvs=random.randint(1,5)
                if tzvs==1:
                    lane_1[14]="|X"
                elif tzvs==2:
                    lane_2[14]="|X"
                elif tzvs==3:
                    lane_4[14]="|X"
                elif tzvs==4:
                    lane_5[14]="|X"
            elif trd_zom_spawn==4:
                lane_4[14]="|Z"
                tzvs=random.randint(1,5)
                if tzvs==1:
                    lane_1[14]="|X"
                elif tzvs==2:
                    lane_2[14]="|X"
                elif tzvs==3:
                    lane_3[14]="|X"
                elif tzvs==4:
                    lane_5[14]="|X"
            elif trd_zom_spawn==5:
                lane_5[14]="|Z"
                tzvs=random.randint(1,5)
                if tzvs==1:
                    lane_2[14]="|X"
                elif tzvs==2:
                    lane_3[14]="|X"
                elif tzvs==3:
                    lane_4[14]="|X"
                elif tzvs==4:
                    lane_1[14]="|X"
            elif trd_zom_spawn==6:
                lane_1[14]="|Z="
                tzvs=random.randint(1,5)
                if tzvs==1:
                    if random.randint(1,2)==1:
                        lane_2[14]="|Z"
                    else:
                        lane_2[14]="|Z="
                elif tzvs==2:
                    if random.randint(1,2)==1:
                        lane_3[14]="|Z"
                    else:
                        lane_3[14]="|Z="
                elif tzvs==3:
                    if random.randint(1,2)==1:
                        lane_4[14]="|Z"
                    else:
                        lane_4[14]="|Z="
                elif tzvs==4:
                    if random.randint(1,2)==1:
                        lane_5[14]="|Z"
                    else:
                        lane_5[14]="|Z="
            elif trd_zom_spawn==7:
                lane_2[14]="|Z="
                tzvs=random.randint(1,5)
                if tzvs==1:
                    if random.randint(1,2)==1:
                        lane_1[14]="|Z"
                    else:
                        lane_1[14]="|Z="
                elif tzvs==2:
                    if random.randint(1,2)==1:
                        lane_3[14]="|Z"
                    else:
                        lane_3[14]="|Z="
                elif tzvs==3:
                    if random.randint(1,2)==1:
                        lane_4[14]="|Z"
                    else:
                        lane_4[14]="|Z="
                elif tzvs==4:
                    if random.randint(1,2)==1:
                        lane_5[14]="|Z"
                    else:
                        lane_5[14]="|Z="
            elif trd_zom_spawn==8:
                lane_3[14]="|Z="
                tzvs=random.randint(1,5)
                if tzvs==1:
                    if random.randint(1,2)==1:
                        lane_2[14]="|Z"
                    else:
                        lane_2[14]="|Z="
                elif tzvs==2:
                    if random.randint(1,2)==1:
                        lane_1[14]="|Z"
                    else:
                        lane_1[14]="|Z="
                elif tzvs==3:
                    if random.randint(1,2)==1:
                        lane_4[14]="|Z"
                    else:
                        lane_4[14]="|Z="
                elif tzvs==4:
                    if random.randint(1,2)==1:
                        lane_5[14]="|Z"
                    else:
                        lane_5[14]="|Z="
            elif trd_zom_spawn==9:
                lane_4[14]="|Z="
                tzvs=random.randint(1,5)
                if tzvs==1:
                    if random.randint(1,2)==1:
                        lane_2[14]="|Z"
                    else:
                        lane_2[14]="|Z="
                elif tzvs==2:
                    if random.randint(1,2)==1:
                        lane_3[14]="|Z"
                    else:
                        lane_3[14]="|Z="
                elif tzvs==3:
                    if random.randint(1,2)==1:
                        lane_1[14]="|Z"
                    else:
                        lane_1[14]="|Z="
                elif tzvs==4:
                    if random.randint(1,2)==1:
                        lane_5[14]="|Z"
                    else:
                        lane_5[14]="|Z="
            elif trd_zom_spawn==10:
                lane_5[14]="|Z="
                tzvs=random.randint(1,5)
                if tzvs==1:
                    if random.randint(1,2)==1:
                        lane_2[14]="|Z"
                    else:
                        lane_2[14]="|Z="
                elif tzvs==2:
                    if random.randint(1,2)==1:
                        lane_3[14]="|Z"
                    else:
                        lane_3[14]="|Z="
                elif tzvs==3:
                    if random.randint(1,2)==1:
                        lane_4[14]="|Z"
                    else:
                        lane_4[14]="|Z="
                elif tzvs==4:
                    if random.randint(1,2)==1:
                        lane_1[14]="|Z"
                    else:
                        lane_1[14]="|Z="
            elif trd_zom_spawn==11:
                lane_1[14]="|X"
            elif trd_zom_spawn==12:
                lane_2[14]="|X"
            elif trd_zom_spawn==13:
                lane_3[14]="|X"
            elif trd_zom_spawn==14:
                lane_4[14]="|X"
            elif trd_zom_spawn==15:
                lane_5[14]="|X"
            elif trd_zom_spawn==16:
                lane_1[14]="|[Z"
                lane_5[14]="|[Z"
            elif trd_zom_spawn==17:
                lane_2[14]="|[Z"
                lane_4[14]="|[Z"
            elif trd_zom_spawn==18:
                lane_3[14]="|[Z"
                lane_2[14]="|[Z"
            elif trd_zom_spawn==19:
                lane_4[14]="|[Z"
                lane_5[14]="|[Z"
            elif trd_zom_spawn==20:
                lane_5[14]="|[Z"
                lane_3[14]="|[Z"
        elif turn==60:
            lane_1[14]="|Bz"
            lane_2[14]="|[Z"
            lane_3[14]="|Bz"
            lane_4[14]="|[Z"
            lane_5[14]="|Bz"
        elif turn==61:
            lane_1[14]="|Z="
            lane_2[14]="|X"
            lane_3[14]="|X"
            lane_4[14]="|X"
            lane_5[14]="|Z="
        elif turn==62:
            lane_1[14]="|Z="
            lane_2[14]="|Bz"
            lane_3[14]="|Bz"
            lane_4[14]="|Bz"
            lane_5[14]="|Z="
        elif turn>63:
            if turn%20==0:
                e1x20=random.randint(1,7)
                if e1x20<=4:
                    lane_1[14]="|Bz"
                elif e1x20==5:
                    lane_1[14]="|Z="
                else:
                    lane_1[14]="|X"
                e2x20=random.randint(1,7)
                if e2x20<=4:
                    lane_2[14]="|Bz"
                elif e2x20==5:
                    lane_2[14]="|Z="
                else:
                    lane_2[14]="|X"
                e3x20=random.randint(1,7)
                if e3x20<=4:
                    lane_3[14]="|Bz"
                elif e3x20==5:
                    lane_3[14]="|Z="
                else:
                    lane_3[14]="|X"
                e4x20=random.randint(1,7)
                if e4x20<=4:
                    lane_4[14]="|Bz"
                elif e4x20==5:
                    lane_4[14]="|Z="
                else:
                    lane_4[14]="|X"
                e5x20=random.randint(1,7)
                if e5x20<=4:
                    lane_5[14]="|Bz"
                elif e5x20==5:
                    lane_5[14]="|Z="
                else:
                    lane_5[14]="|X"
            elif turn%20==1:
                e1x21=random.randint(1,6)
                if e1x21<=3:
                    lane_1[14]="|Bz"
                elif e1x21==4:
                    lane_1[14]="|[Z"
                elif e1x21==5:
                    lane_1[14]="|Z="
                else:
                    lane_1[14]="|Z"
                e2x21=random.randint(1,6)
                if e2x21<=3:
                    lane_2[14]="|Bz"
                elif e2x21==4:
                    lane_2[14]="|[Z"
                elif e2x21==5:
                    lane_2[14]="|Z="
                else:
                    lane_2[14]="|Z"
                e3x21=random.randint(1,6)
                if e3x21<=3:
                    lane_3[14]="|Bz"
                elif e3x21==4:
                    lane_3[14]="|[Z"
                elif e3x21==5:
                    lane_3[14]="|Z="
                else:
                    lane_3[14]="|Z"
                e4x21=random.randint(1,6)
                if e4x21<=3:
                    lane_4[14]="|Bz"
                elif e4x21==4:
                    lane_4[14]="|[Z"
                elif e4x21==5:
                    lane_4[14]="|Z="
                else:
                    lane_4[14]="|Z"
                e5x21=random.randint(1,6)
                if e5x21<=3:
                    lane_5[14]="|Bz"
                elif e5x21==4:
                    lane_5[14]="|[Z"
                elif e5x21==5:
                    lane_5[14]="|Z="
                else:
                    lane_5[14]="|Z"
            elif turn%20==2:
                e1x22=random.randint(1,7)
                if e1x22==1:
                    lane_1[14]="|[Z"
                elif e1x22==2:
                    lane_1[14]="|X"
                elif e1x22<=4:
                    lane_1[14]="|Z="
                elif e1x22<=6:
                    lane_1[14]="|Bz"
                else:
                    lane_1[14]="|Z"
                e2x22=random.randint(1,7)
                if e2x22==1:
                    lane_2[14]="|[Z"
                elif e2x22==2:
                    lane_2[14]="|X"
                elif e2x22<=4:
                    lane_2[14]="|Z="
                elif e2x22<=6:
                    lane_2[14]="|Bz"
                else:
                    lane_2[14]="|Z"
                e3x22=random.randint(1,7)
                if e3x22==1:
                    lane_3[14]="|[Z"
                elif e3x22==2:
                    lane_3[14]="|X"
                elif e3x22<=4:
                    lane_3[14]="|Z="
                elif e3x22<=6:
                    lane_3[14]="|Bz"
                else:
                    lane_3[14]="|Z"
                e4x22=random.randint(1,7)
                if e4x22==1:
                    lane_4[14]="|[Z"
                elif e4x22==2:
                    lane_4[14]="|X"
                elif e4x22<=4:
                    lane_4[14]="|Z="
                elif e4x22<=6:
                    lane_4[14]="|Bz"
                else:
                    lane_4[14]="|Z"
                e5x22=random.randint(1,7)
                if e5x22==1:
                    lane_5[14]="|[Z"
                elif e5x22==2:
                    lane_5[14]="|X"
                elif e5x22<=4:
                    lane_5[14]="|Z="
                elif e5x22<=6:
                    lane_5[14]="|Bz"
                else:
                    lane_5[14]="|Z"
            elif turn%20!=18 and turn%20!=19:
                end_1=random.randint(1,8)
                if end_1<=2:
                    lane_1[14]="|Z"
                elif end_1==3:
                    lane_1[14]="|[Z"
                elif end_1==4:
                    lane_1[14]="|Z="
                elif end_1<=6:
                    lane_1[14]="|X"
                end_2=random.randint(1,8)
                if end_2<=2:
                    lane_2[14]="|Z"
                elif end_2==3:
                    lane_2[14]="|[Z"
                elif end_2==4:
                    lane_2[14]="|Z="
                elif end_2<=6:
                    lane_2[14]="|X"
                end_3=random.randint(1,8)
                if end_3<=2:
                    lane_3[14]="|Z"
                elif end_3==3:
                    lane_3[14]="|[Z"
                elif end_3==4:
                    lane_3[14]="|Z="
                elif end_3<=6:
                    lane_3[14]="|X"
                end_4=random.randint(1,8)
                if end_4<=2:
                    lane_4[14]="|Z"
                elif end_4==3:
                    lane_4[14]="|[Z"
                elif end_4==4:
                    lane_4[14]="|Z="
                elif end_4<=6:
                    lane_4[14]="|X"
                end_5=random.randint(1,8)
                if end_5<=2:
                    lane_5[14]="|Z"
                elif end_5==3:
                    lane_5[14]="|[Z"
                elif end_5==4:
                    lane_5[14]="|Z="
                elif end_5<=6:
                    lane_5[14]="|X"

        #plant func
        #sun gen
        for i in range(len(lane_1)):
            if "☀️" in lane_1[i]:
                en+=3
            #moon&heart func
            if ghost_lane_1[i]==1:
                lane_1[i]=lane_1[i].translate(moon_replace).translate(heart_replace).translate(dou_heart_replace).strip()
            elif ghost_lane_1[i]==0:
                if lane_1[i]=="🌕":
                    lane_1[i]="🌙🌟"
                    ghost_lane_1[i]=moons
                elif lane_1[i]=="💗":
                    lane_1[i]="❤️❥"
                    ghost_lane_1[i]=hearts
                elif lane_1[i]=="💞":
                    lane_1[i]="💕❥"
                    ghost_lane_1[i]=dou_hearts
                elif "⚡" in lane_1[i]:
                    lane_1[i]="▯"
                    for i in range(len(lane_1)):
                        if "z" in lane_1[i].lower() or "X" in lane_1[i]:
                            if "z" in lane_1[i]:
                                if i==14:
                                    if lane_1[i]=="|bz":
                                        lane_1[i]="|z"
                                    elif lane_1[i]=="|Bz":
                                        lane_1[i]=="|bz"
                                else:
                                    if lane_1[i]=="bz":
                                        lane_1[i]="z"
                                    elif lane_1[i]=="Bz":
                                        lane_1[i]="bz"
                            elif i==14:
                                lane_1[i]="|▯"
                            else:
                                lane_1[i]="▯"
            if ghost_lane_1[i]>0:
                ghost_lane_1[i]-=1
        proj_num=14
        while proj_num>-1:
            if "🌟" in lane_1[proj_num]:
                if lane_1[proj_num+1]=="▯":
                    lane_1[proj_num+1]="🌟"
                    lane_1[proj_num]=lane_1[proj_num].translate(star_begone).strip()
                    if lane_1[proj_num]=="":
                        lane_1[proj_num]="▯"
                elif "z" in lane_1[proj_num+1].lower() or lane_1[proj_num+1]=="X":
                    if "[" in lane_1[proj_num+1]:
                        lane_1[proj_num+1]="Z"
                    elif lane_1[proj_num+1]=="bz":
                        lane_1[proj_num+1]="z"
                    elif lane_1[proj_num+1]=="Bz":
                        lane_1[proj_num+1]="bz"
                    else:
                        lane_1[proj_num+1]="▯"
                    lane_1[proj_num]=lane_1[proj_num].translate(star_begone).strip()
                    if lane_1[proj_num]=="":
                        lane_1[proj_num]="▯"
                elif "🌟" in lane_1[13]:
                    lane_1[13]=lane_1[13].translate(star_begone).strip()
                    if lane_1[13]=="":
                        lane_1[13]="▯"
                else:
                    lane_1[proj_num+1]=lane_1[proj_num+1]+"🌟"
                    lane_1[proj_num]=lane_1[proj_num].translate(star_begone).strip()
                    if lane_1[proj_num]=="":
                        lane_1[proj_num]="▯"
            elif "❥" in lane_1[proj_num]:
                if lane_1[proj_num+1]=="▯":
                    lane_1[proj_num+1]="❥"
                    lane_1[proj_num]=lane_1[proj_num].translate(heart_proj_begone).strip()
                    if lane_1[proj_num]=="":
                        lane_1[proj_num]="▯"
                elif "z" in lane_1[proj_num+1].lower() or lane_1[proj_num+1]=="X":
                    if "[" in lane_1[proj_num+1]:
                        lane_1[proj_num+1]="Z"
                    elif lane_1[proj_num+1]=="bz":
                        lane_1[proj_num+1]="z"
                    elif lane_1[proj_num+1]=="Bz":
                        lane_1[proj_num+1]="bz"
                    else:
                        lane_1[proj_num+1]="▯"
                    lane_1[proj_num]=lane_1[proj_num].translate(heart_proj_begone).strip()
                    if lane_1[proj_num]=="":
                        lane_1[proj_num]="▯"
                elif "❥" in lane_1[13]:
                    lane_1[13]=lane_1[13].translate(heart_proj_begone).strip()
                    if lane_1[13]=="":
                        lane_1[13]="▯"
                else:
                    lane_1[proj_num+1]=lane_1[proj_num+1]+"❥"
                    lane_1[proj_num]=lane_1[proj_num].translate(heart_proj_begone).strip()
                    if lane_1[proj_num]=="":
                        lane_1[proj_num]="▯"
            proj_num-=1
        for i in range(len(lane_2)):
            if "☀️" in lane_2[i]:
                en+=3
            #moon&heart func
            if ghost_lane_2[i]==1:
               lane_2[i]=lane_2[i].translate(moon_replace).translate(heart_replace).translate(dou_heart_replace).strip()
            elif ghost_lane_2[i]==0:
                if lane_2[i]=="🌕":
                    lane_2[i]="🌙🌟"
                    ghost_lane_2[i]=moons
                elif lane_2[i]=="💗":
                    lane_2[i]="❤️❥"
                    ghost_lane_2[i]=hearts
                elif lane_2[i]=="💞":
                    lane_2[i]="💕❥"
                    ghost_lane_2[i]=dou_hearts
                elif "⚡" in lane_2[i]:
                    lane_2[i]="▯"
                    for i in range(len(lane_2)):
                        if "z" in lane_2[i].lower() or "X" in lane_2[i]:
                            if "z" in lane_2[i]:
                                if i==14:
                                    if lane_2[i]=="|bz":
                                        lane_2[i]="|z"
                                    elif lane_2[i]=="|Bz":
                                        lane_2[i]=="|bz"
                                else:
                                    if lane_2[i]=="bz":
                                        lane_2[i]="z"
                                    elif lane_2[i]=="Bz":
                                        lane_2[i]="bz"
                            elif i==14:
                                lane_2[i]="|▯"
                            else:
                                lane_2[i]="▯"
            if ghost_lane_2[i]>0:
                ghost_lane_2[i]-=1
        proj_num=14
        while proj_num>-1:
            if "🌟" in lane_2[proj_num]:
                if lane_2[proj_num+1]=="▯":
                    lane_2[proj_num+1]="🌟"
                    lane_2[proj_num]=lane_2[proj_num].translate(star_begone).strip()
                    if lane_2[proj_num]=="":
                        lane_2[proj_num]="▯"
                elif "z" in lane_2[proj_num+1].lower() or lane_2[proj_num+1]=="X":
                    if "[" in lane_2[proj_num+1]:
                        lane_2[proj_num+1]="Z"
                    elif lane_2[proj_num+1]=="bz":
                        lane_2[proj_num+1]="z"
                    elif lane_2[proj_num+1]=="Bz":
                        lane_2[proj_num+1]="bz"
                    else:
                        lane_2[proj_num+1]="▯"
                    lane_2[proj_num]=lane_2[proj_num].translate(star_begone).strip()
                    if lane_2[proj_num]=="":
                        lane_2[proj_num]="▯"
                elif "🌟" in lane_2[13]:
                    lane_2[13]=lane_2[13].translate(star_begone).strip()
                    if lane_2[13]=="":
                        lane_2[13]="▯"
                else:
                    lane_2[proj_num+1]=lane_2[proj_num+1]+"🌟"
                    lane_2[proj_num]=lane_2[proj_num].translate(star_begone).strip()
                    if lane_2[proj_num]=="":
                        lane_2[proj_num]="▯"
            elif "❥" in lane_2[proj_num]:
                if lane_2[proj_num+1]=="▯":
                    lane_2[proj_num+1]="❥"
                    lane_2[proj_num]=lane_2[proj_num].translate(heart_proj_begone).strip()
                    if lane_2[proj_num]=="":
                        lane_2[proj_num]="▯"
                elif "z" in lane_2[proj_num+1].lower() or lane_2[proj_num+1]=="X":
                    if "[" in lane_2[proj_num+1]:
                        lane_2[proj_num+1]="Z"
                    elif lane_2[proj_num+1]=="bz":
                        lane_2[proj_num+1]="z"
                    elif lane_2[proj_num+1]=="Bz":
                        lane_2[proj_num+1]="bz"
                    else:
                        lane_2[proj_num+1]="▯"
                    lane_2[proj_num]=lane_2[proj_num].translate(heart_proj_begone).strip()
                    if lane_2[proj_num]=="":
                        lane_2[proj_num]="▯"
                elif "❥" in lane_2[13]:
                    lane_2[13]=lane_2[13].translate(heart_proj_begone).strip()
                    if lane_2[13]=="":
                        lane_2[13]="▯"
                else:
                    lane_2[proj_num+1]=lane_2[proj_num+1]+"❥"
                    lane_2[proj_num]=lane_2[proj_num].translate(heart_proj_begone).strip()
                    if lane_2[proj_num]=="":
                        lane_2[proj_num]="▯"
            proj_num-=1
        for i in range(len(lane_3)):
            if "☀️" in lane_3[i]:
                en+=3
            #moon&heart func
            if ghost_lane_3[i]==1:
                lane_3[i]=lane_3[i].translate(moon_replace).translate(heart_replace).translate(dou_heart_replace).strip()
            elif ghost_lane_3[i]==0:
                if lane_3[i]=="🌕":
                    lane_3[i]="🌙🌟"
                    ghost_lane_3[i]=moons
                elif lane_3[i]=="💗":
                    lane_3[i]="❤️❥"
                    ghost_lane_3[i]=hearts
                elif lane_3[i]=="💞":
                    lane_3[i]="💕❥"
                    ghost_lane_3[i]=dou_hearts
                elif "⚡" in lane_3[i]:
                    lane_3[i]="▯"
                    for i in range(len(lane_3)):
                        if "z" in lane_3[i].lower() or "X" in lane_3[i]:
                            if "z" in lane_3[i]:
                                if i==14:
                                    if lane_3[i]=="|bz":
                                        lane_3[i]="|z"
                                    elif lane_3[i]=="|Bz":
                                        lane_3[i]=="|bz"
                                else:
                                    if lane_3[i]=="bz":
                                        lane_3[i]="z"
                                    elif lane_3[i]=="Bz":
                                        lane_3[i]="bz"
                            elif i==14:
                                lane_3[i]="|▯"
                            else:
                                lane_3[i]="▯"
            if ghost_lane_3[i]>0:
                ghost_lane_3[i]-=1
        proj_num=14
        while proj_num>-1:
            if "🌟" in lane_3[proj_num]:
                if lane_3[proj_num+1]=="▯":
                    lane_3[proj_num+1]="🌟"
                    lane_3[proj_num]=lane_3[proj_num].translate(star_begone).strip()
                    if lane_3[proj_num]=="":
                        lane_3[proj_num]="▯"
                elif "z" in lane_3[proj_num+1].lower() or lane_3[proj_num+1]=="X":
                    if "[" in lane_3[proj_num+1]:
                        lane_3[proj_num+1]="Z"
                    elif lane_3[proj_num+1]=="bz":
                        lane_3[proj_num+1]="z"
                    elif lane_3[proj_num+1]=="Bz":
                        lane_3[proj_num+1]="bz"
                    else:
                        lane_3[proj_num+1]="▯"
                    lane_3[proj_num]=lane_3[proj_num].translate(star_begone).strip()
                    if lane_3[proj_num]=="":
                        lane_3[proj_num]="▯"
                elif "🌟" in lane_3[13]:
                    lane_3[13]=lane_3[13].translate(star_begone).strip()
                    if lane_3[13]=="":
                        lane_3[13]="▯"
                else:
                    lane_3[proj_num+1]=lane_3[proj_num+1]+"🌟"
                    lane_3[proj_num]=lane_3[proj_num].translate(star_begone).strip()
                    if lane_3[proj_num]=="":
                        lane_3[proj_num]="▯"
            elif "❥" in lane_3[proj_num]:
                if lane_3[proj_num+1]=="▯":
                    lane_3[proj_num+1]="❥"
                    lane_3[proj_num]=lane_3[proj_num].translate(heart_proj_begone).strip()
                    if lane_3[proj_num]=="":
                        lane_3[proj_num]="▯"
                elif "z" in lane_3[proj_num+1].lower() or lane_3[proj_num+1]=="X":
                    if "[" in lane_1[proj_num+1]:
                        lane_3[proj_num+1]="Z"
                    elif lane_3[proj_num+1]=="bz":
                        lane_3[proj_num+1]="z"
                    elif lane_3[proj_num+1]=="Bz":
                        lane_3[proj_num+1]="bz"
                    else:
                        lane_3[proj_num+1]="▯"
                    lane_3[proj_num]=lane_3[proj_num].translate(heart_proj_begone).strip()
                    if lane_3[proj_num]=="":
                        lane_3[proj_num]="▯"
                elif "❥" in lane_3[13]:
                    lane_3[13]=lane_3[13].translate(heart_proj_begone).strip()
                    if lane_3[13]=="":
                        lane_3[13]="▯"
                else:
                    lane_3[proj_num+1]=lane_3[proj_num+1]+"❥"
                    lane_3[proj_num]=lane_3[proj_num].translate(heart_proj_begone).strip()
                    if lane_3[proj_num]=="":
                        lane_3[proj_num]="▯"
            proj_num-=1
        for i in range(len(lane_4)):
            if "☀️" in lane_4[i]:
                en+=3
            #moon&heart func
            if ghost_lane_4[i]==1:
                lane_4[i]=lane_4[i].translate(moon_replace).translate(heart_replace).translate(dou_heart_replace).strip()
            elif ghost_lane_4[i]==0:
                if lane_4[i]=="🌕":
                    lane_4[i]="🌙🌟"
                    ghost_lane_4[i]=moons
                elif lane_4[i]=="💗":
                    lane_4[i]="❤️❥"
                    ghost_lane_4[i]=hearts
                elif lane_4[i]=="💞":
                    lane_4[i]="💕❥"
                    ghost_lane_4[i]=dou_hearts
                elif "⚡" in lane_4[i]:
                    lane_4[i]="▯"
                    for i in range(len(lane_4)):
                        if "z" in lane_4[i].lower() or "X" in lane_4[i]:
                            if "z" in lane_4[i]:
                                if i==14:
                                    if lane_4[i]=="|bz":
                                        lane_4[i]="|z"
                                    elif lane_4[i]=="|Bz":
                                        lane_4[i]=="|bz"
                                else:
                                    if lane_4[i]=="bz":
                                        lane_4[i]="z"
                                    elif lane_4[i]=="Bz":
                                        lane_4[i]="bz"
                            elif i==14:
                                lane_4[i]="|▯"
                            else:
                                lane_4[i]="▯"
            if ghost_lane_4[i]>0:
                ghost_lane_4[i]-=1
        proj_num=14
        while proj_num>-1:
            if "🌟" in lane_4[proj_num]:
                if lane_4[proj_num+1]=="▯":
                    lane_4[proj_num+1]="🌟"
                    lane_4[proj_num]=lane_4[proj_num].translate(star_begone).strip()
                    if lane_4[proj_num]=="":
                        lane_4[proj_num]="▯"
                elif "z" in lane_4[proj_num+1].lower() or lane_4[proj_num+1]=="X":
                    if "[" in lane_4[proj_num+1]:
                        lane_4[proj_num+1]="Z"
                    elif lane_4[proj_num+1]=="bz":
                        lane_4[proj_num+1]="z"
                    elif lane_4[proj_num+1]=="Bz":
                        lane_4[proj_num+1]="bz"
                    else:
                        lane_4[proj_num+1]="▯"
                    lane_4[proj_num]=lane_4[proj_num].translate(star_begone).strip()
                    if lane_4[proj_num]=="":
                        lane_4[proj_num]="▯"
                elif "🌟" in lane_4[13]:
                    lane_4[13]=lane_4[13].translate(star_begone).strip()
                    if lane_4[13]=="":
                        lane_4[13]="▯"
                else:
                    lane_4[proj_num+1]=lane_4[proj_num+1]+"🌟"
                    lane_4[proj_num]=lane_4[proj_num].translate(star_begone).strip()
                    if lane_4[proj_num]=="":
                        lane_4[proj_num]="▯"
            elif "❥" in lane_4[proj_num]:
                if lane_4[proj_num+1]=="▯":
                    lane_4[proj_num+1]="❥"
                    lane_4[proj_num]=lane_4[proj_num].translate(heart_proj_begone).strip()
                    if lane_4[proj_num]=="":
                        lane_4[proj_num]="▯"
                elif "z" in lane_4[proj_num+1].lower() or lane_4[proj_num+1]=="X":
                    if "[" in lane_4[proj_num+1]:
                        lane_4[proj_num+1]="Z"
                    elif lane_4[proj_num+1]=="bz":
                        lane_4[proj_num+1]="z"
                    elif lane_4[proj_num+1]=="Bz":
                        lane_4[proj_num+1]="bz"
                    else:
                        lane_4[proj_num+1]="▯"
                    lane_4[proj_num]=lane_4[proj_num].translate(heart_proj_begone).strip()
                    if lane_4[proj_num]=="":
                        lane_4[proj_num]="▯"
                elif "❥" in lane_4[13]:
                    lane_4[13]=lane_4[13].translate(heart_proj_begone).strip()
                    if lane_4[13]=="":
                        lane_4[13]="▯"
                else:
                    lane_4[proj_num+1]=lane_4[proj_num+1]+"❥"
                    lane_4[proj_num]=lane_4[proj_num].translate(heart_proj_begone).strip()
                    if lane_4[proj_num]=="":
                        lane_4[proj_num]="▯"
            proj_num-=1
        for i in range(len(lane_5)):
            if "☀️" in lane_5[i]:
                en+=3
            #moon&heart func
            if ghost_lane_5[i]==1:
                lane_5[i]=lane_5[i].translate(moon_replace).translate(heart_replace).translate(dou_heart_replace).strip()
            elif ghost_lane_5[i]==0:
                if lane_5[i]=="🌕":
                    lane_5[i]="🌙🌟"
                    ghost_lane_5[i]=moons
                elif lane_5[i]=="💗":
                    lane_5[i]="❤️❥"
                    ghost_lane_5[i]=hearts
                elif lane_5[i]=="💞":
                    lane_5[i]="💕❥"
                    ghost_lane_5[i]=dou_hearts
                elif "⚡" in lane_5[i]:
                    lane_5[i]="▯"
                    for i in range(len(lane_5)):
                        if "z" in lane_5[i].lower() or "X" in lane_5[i]:
                            if "z" in lane_5[i]:
                                if i==14:
                                    if lane_5[i]=="|bz":
                                        lane_5[i]="|z"
                                    elif lane_5[i]=="|Bz":
                                        lane_5[i]=="|bz"
                                else:
                                    if lane_5[i]=="bz":
                                        lane_5[i]="z"
                                    elif lane_5[i]=="Bz":
                                        lane_5[i]="bz"
                            elif i==14:
                                lane_5[i]="|▯"
                            else:
                                lane_5[i]="▯"
            if ghost_lane_5[i]>0:
                ghost_lane_5[i]-=1
        proj_num=14
        while proj_num>-1:
            if "🌟" in lane_5[proj_num]:
                if lane_5[proj_num+1]=="▯":
                    lane_5[proj_num+1]="🌟"
                    lane_5[proj_num]=lane_5[proj_num].translate(star_begone).strip()
                    if lane_5[proj_num]=="":
                        lane_5[proj_num]="▯"
                elif "z" in lane_5[proj_num+1].lower() or lane_5[proj_num+1]=="X":
                    if "[" in lane_5[proj_num+1]:
                        lane_5[proj_num+1]="Z"
                    elif lane_5[proj_num+1]=="bz":
                        lane_5[proj_num+1]="z"
                    elif lane_5[proj_num+1]=="Bz":
                        lane_5[proj_num+1]="bz"
                    else:
                        lane_5[proj_num+1]="▯"
                    lane_5[proj_num]=lane_5[proj_num].translate(star_begone).strip()
                    if lane_5[proj_num]=="":
                        lane_5[proj_num]="▯"
                elif "🌟" in lane_5[13]:
                    lane_5[13]=lane_5[13].translate(star_begone).strip()
                    if lane_5[13]=="":
                        lane_5[13]="▯"
                else:
                    lane_5[proj_num+1]=lane_5[proj_num+1]+"🌟"
                    lane_5[proj_num]=lane_5[proj_num].translate(star_begone).strip()
                    if lane_5[proj_num]=="":
                        lane_5[proj_num]="▯"
            elif "❥" in lane_5[proj_num]:
                if lane_5[proj_num+1]=="▯":
                    lane_5[proj_num+1]="❥"
                    lane_5[proj_num]=lane_5[proj_num].translate(heart_proj_begone).strip()
                    if lane_5[proj_num]=="":
                        lane_5[proj_num]="▯"
                elif "z" in lane_5[proj_num+1].lower() or lane_5[proj_num+1]=="X":
                    if "[" in lane_5[proj_num+1]:
                        lane_5[proj_num+1]="Z"
                    elif lane_5[proj_num+1]=="bz":
                        lane_5[proj_num+1]="z"
                    elif lane_5[proj_num+1]=="Bz":
                        lane_5[proj_num+1]="bz"
                    else:
                        lane_5[proj_num+1]="▯"
                    lane_5[proj_num]=lane_5[proj_num].translate(heart_proj_begone).strip()
                    if lane_5[proj_num]=="":
                        lane_5[proj_num]="▯"
                elif "❥" in lane_5[13]:
                    lane_5[13]=lane_5[13].translate(heart_proj_begone).strip()
                    if lane_5[13]=="":
                        lane_5[13]="▯"
                else:
                    lane_5[proj_num+1]=lane_5[proj_num+1]+"❥"
                    lane_5[proj_num]=lane_5[proj_num].translate(heart_proj_begone).strip()
                    if lane_5[proj_num]=="":
                        lane_5[proj_num]="▯"
            proj_num-=1
    else:
        turn_end=True

    #display field
    print(f"Turn: {turn}                  Energy: {en}")
    print("  ","1",lane_1[0],lane_1[1],lane_1[2],lane_1[3],lane_1[4],lane_1[5],lane_1[6],lane_1[7],lane_1[8],lane_1[9],lane_1[10],lane_1[11],lane_1[12],lane_1[13],lane_1[14])
    print("  ","2",lane_2[0],lane_2[1],lane_2[2],lane_2[3],lane_2[4],lane_2[5],lane_2[6],lane_2[7],lane_2[8],lane_2[9],lane_2[10],lane_2[11],lane_2[12],lane_2[13],lane_2[14])
    print("🏡","3",lane_3[0],lane_3[1],lane_3[2],lane_3[3],lane_3[4],lane_3[5],lane_3[6],lane_3[7],lane_3[8],lane_3[9],lane_3[10],lane_3[11],lane_3[12],lane_3[13],lane_3[14])
    print("  ","4",lane_4[0],lane_4[1],lane_4[2],lane_4[3],lane_4[4],lane_4[5],lane_4[6],lane_4[7],lane_4[8],lane_4[9],lane_4[10],lane_4[11],lane_4[12],lane_4[13],lane_4[14])
    print("  ","5",lane_5[0],lane_5[1],lane_5[2],lane_5[3],lane_5[4],lane_5[5],lane_5[6],lane_5[7],lane_5[8],lane_5[9],lane_5[10],lane_5[11],lane_5[12],lane_5[13],lane_5[14])
    if pIn.lower().strip()=="end":
        break
    #input
    if turn==24 or (turn>25 and turn%20==19):
        print("\"They seem to be preparing themselves.\"")
    if "z" in lane_1[0].lower() or "X" in lane_1[0] or "z" in lane_2[0].lower() or "X" in lane_2[0] or "z" in lane_3[0].lower() or "X" in lane_3[0] or "z" in lane_4[0].lower() or "X" in lane_4[0] or "z" in lane_5[0].lower() or "X" in lane_5[0]:
        print("\"I think this might be the end...\"")
    print("___________________________________________________________________")
    print("|  Gain Energy (+5)    Dictionary (0)        End Game (end)       |")
    print(f"|  Plant Sun (-{sun_cost})     Plant Star (-{star_cost})     Plant Moon (-{moon_cost})      |")
    print(f"|  Plant Heart (-{heart_cost})   Plant Bomb (-{bomb_cost})     Plant Lightning (-{light_cost}) |")
    while True:
        pIn=input(": ")
        if pIn.lower().strip()=="gain energy" or pIn.lower().strip()=="gain" or pIn.lower().strip()=="energy" or pIn.lower().strip()=="e":
            print("")
            print("Gained 5 energy!")
            print("")
            en+=5
            break
        elif "dict" in pIn.lower().strip():
            dictionary()
            turn_end=False
            break
        elif pIn.lower().strip()=="end":
            print(f"Survived until turn {turn}!")
            break
        #sun plant func
        elif pIn.lower().strip()=="plant sun" or pIn.lower().strip()=="sun":
            if en>=sun_cost:
                print("\"Which lane do you want to plant Sun in?\" (1-5)")
                lane=input("/")
                try:
                    if int(lane)>0 and int(lane)<6:
                        sun(lane)
                        break
                    else:
                        print("Not a lane. Try again.")
                except:
                    print("Unable to properly plant Sun. Try something else.")
            else:
                print("\"Not enough energy!\"")
        #star plant func
        elif pIn.lower().strip()=="plant star" or pIn.lower().strip()=="star":
            if en>=star_cost:
                print("\"Which lane do you want to plant Star in?\" (1-5)")
                lane=input("/")
                try:
                    if int(lane)>0 and int(lane)<6:
                        star(lane)
                        break
                    else:
                        print("Not a lane. Try again.")
                except:
                    print("Unable to properly plant Star. Try something else.")
            else:
                print("\"Not enough energy!\"")
        #moon plant func
        elif pIn.lower().strip()=="plant moon" or pIn.lower().strip()=="moon":
            if en>=moon_cost:
                print("\"Which lane do you want to plant Moon in?\" (1-5)")
                lane=input("/")
                try:
                    if int(lane)>0 and int(lane)<6:
                        moon(lane)
                        break
                    else:
                        print("Not a lane. Try again.")
                except:
                    print("Unable to properly plant Moon. Try something else.")
            else:
                print("\"Not enough energy!\"")
        #heart plant func
        elif pIn.lower().strip()=="plant heart" or pIn.lower().strip()=="heart":
            if en>=heart_cost:
                print("\"Which lane do you want to plant Heart in?\" (1-5)")
                lane=input("/")
                try:
                    if int(lane)>0 and int(lane)<6:
                        heart(lane)
                        break
                    else:
                        print("Not a lane. Try again.")
                except:
                    print("Unable to properly plant Heart. Try something else.")
            else:
                print("\"Not enough energy!\"")
        #bomb plant func
        elif pIn.lower().strip()=="plant bomb" or pIn.lower().strip()=="bomb":
            if en>=bomb_cost:
                print("\"Which lane do you want to plant Bomb in?\" (1-5)")
                lane=input("/")
                try:
                    if int(lane)>0 and int(lane)<6:
                        print(lane)
                        bomb(lane)
                        break
                    else:
                        print("Not a lane. Try again.")
                except:
                    print("Unable to properly plant Bomb. Try something else.")
            else:
                print("\"Not enough energy!\"")
        #lighting plant func
        elif pIn.lower().strip()=="plant lightning" or pIn.lower().strip()=="plant light"or pIn.lower().strip()=="lightning" or pIn.lower().strip()=="light":
            if en>=light_cost:
                print("\"Which lane do you want to plant Lightning in?\" (1-5)")
                lane=input("/")
                try:
                    if int(lane)>0 and int(lane)<6:
                        print(lane)
                        light(lane)
                        break
                    else:
                        print("Not a lane. Try again.")
                except:
                    print("Unable to properly plant Lightning. Try something else.")
            else:
                print("\"Not enough energy!\"")
    if pIn.lower().strip()=="end":
        break
