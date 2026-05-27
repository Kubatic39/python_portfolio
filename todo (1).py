import time
import random
#functions
def add():
    print("PLANET HAS BEEN FORMED. PLEASE GIVE IT A NAME.")
    planet_name=input("")
    planet_reaction=random.randint(1,3)
    if planet_name.title().strip()=="":
        print("CREATION CANCELED. RETURNING TO TERMINAL...")
        time.sleep(1)
    else:
        if planet_reaction==1 and planet_name.title().strip()!="Sun":
            print("SUCH A LOVELY NAME FOR A LOVELY PLANET")
        elif planet_reaction==2 and planet_name.title().strip()!="Sun":
            print("GREAT CHOICE")
        elif planet_reaction==3 and planet_name.title().strip()!="Sun":
            print("WONDERFUL NAME, USER")
        else:
            print("THE SUN IS THE MOST IMPORTANT STAR FOR OUR SOLAR SYSTEM. GREAT JOB.")
        planet_list.append(planet_name.title().strip())
        time.sleep(1)
        print("HEADING BACK TO TERMINAL WITH NEW CREATION...")
def done():
    print("WHICH PLANET HAVE YOU COMPLETED?")
    planet_done=input("")
    if planet_done.title().strip() in planet_list:
        print(f"[{planet_done.upper().strip()}] HAS BEEN COMPLETED. CONGRATUATIONS")
        planet_list.remove(planet_done.title().strip())
        sus_planets.append(planet_done.title().strip())
        time.sleep(1)
    else:
        print(f"UNABLE TO LOCATE [{planet_done.upper().strip()}]")
        print("RETURNING TO TERMINAL...")
        time.sleep(2)
def remove():
    print("WHICH PLANET WILL YOU WANT TO DELETE [ENTER NOTHING TO DELETE THE ENTIRE SOLAR SYSTEM]")
    delete_func=input("")
    if delete_func.title().strip() in planet_list:
        planet_list.remove(delete_func.title().strip())
        print(f"[{delete_func.upper().strip()}] HAS BEEN DELETED")
    elif delete_func.title().strip() in sus_planets:
        sus_planets.remove(delete_func.title().strip())
    elif delete_func.title().strip()=="":
        planet_list.clear()
        sus_planets.clear()
        print("DESTROYING SOLAR SYSTEM...")
        time.sleep(2)
        print("ALL PLANETS HAVE BEEN DESTROYED")
    else:
        print("ERROR")
        print(f"UNABLE TO LOCATE [{delete_func.upper().strip()}]")
        time.sleep(0.5)
        print("RETURNING TO TERMINAL...")
        time.sleep(2)

#intro
planet_list=[]
sus_planets=[]
print("OPENING TERMINAL...")
time.sleep(2)
print("WELCOME USER...")
time.sleep(1)
print("I AM YOUR SOLAR SYSTEM CREATON AND CARE SYSTEM")
time.sleep(1.5)
print("WHAT TASK SHALL I ASSIST YOU IN?")
time.sleep(0.7)
while True:
    if len(planet_list)>=1 or len(sus_planets)>=1:
        print("                                                            [Solar System]")
        print("--------------------------------------------------------------------------------------------------------------------------------------------")
    if len(planet_list)>=1:
        print("PLANET LIST:")
        for i in range(len(planet_list)):
            print(planet_list[i])
        print("")
    if len(sus_planets)>=1:
        print("COMPLETE PLANETS:")
        for i in range(len(sus_planets)):
            print(sus_planets[i])
        print("")
    if len(planet_list)>=1 or len(sus_planets)>=1:
        print("--------------------------------------------------------------------------------------------------------------------------------------------")
    print("[FORM PLANET(add)] [COMPLETE PLANET(done)] [DELETE PLANET/SOLAR SYSTEM(remove)] [EXIT PLANET MANAGER(exit)]")
    terminal_input=input("")
    if terminal_input.title().strip()=="Add" or terminal_input.title().strip()=="Form Planet" or terminal_input.title().strip()=="Form":
        add()
    elif terminal_input.title().strip()=="Done" or terminal_input.title().strip()=="Complete Planet" or terminal_input.title().strip()=="Finish" or terminal_input.title().strip()=="Complete":
        done()
    elif terminal_input.title().strip()=="Remove" or terminal_input.title().strip()=="Delete Planet" or terminal_input.title().strip()=="Del" or terminal_input.title().strip()=="Delete Solar System" or terminal_input.title().strip()=="Delete" or terminal_input.lower().strip()=="delete planet/solar system":
        remove()
    elif terminal_input.title().strip()=="Exit" or terminal_input.title().strip()=="Exit Planet Manager" or terminal_input.title().strip()=="End":
        print("TERMINATING TERMINAL...")
        break


