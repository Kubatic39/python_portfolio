#guest list
guests = [
"Alice", "Bob", "Charlie", "David", "Eve",
"Frank", "Grace", "Heidi", "Ivan", "Judy",
"Kevin", "Liam", "Mallory", "Nia", "Oscar",
"Peggy", "Quinn", "Riley", "Sybil", "Trent",
"Uma", "Victor", "Walter", "Xander", "Yara",
"Zane", "Amari", "Blake", "Casey", "Dakota"
]

#main_controls
def add_guest():
    global guests
    print("Who do you want to add?")
    add_guest=input(": ")
    guests.append(add_guest.title())
def add_VIP():
    global guests
    print("Who do you wish to add?")
    add_vip=input(": ")
    guests.insert(0, add_vip.title())
def replace():
    global guests
    remove_guest=input("Which guest do you want to remove?: ")
    if remove_guest.title() in guests:
        add_guest=input(f"Who do you want to replace {remove_guest.title()} with?: ")
        removed_guest_num=guests.index(remove_guest.title())
        guests.pop(removed_guest_num)
        guests.insert(removed_guest_num,add_guest.title())
    else:
        print(f"Unable to locate \"{remove_guest.title()}\" in guest list.")
        print("Canceling interface...")
def display_list():
    global guests
    """
    guest_num=0
    for i in range(len(guests)):
        print(guests[guest_num])
        guest_num+=1
    """
    print(guests)
    print(f"Attendees: {len(guests)}")
#main
while True:
    print("Welcome to guest controls")
    print("Add Guests(add), Add VIPs(vip), Replace Guest(rep), or Display Guest List(dis)")
    guest_logs=input(": ")
    #challenge 1.1
    if guest_logs.title()=="Add Guests" or guest_logs.title()=="Add":
        add_guest()
    #challenge 1.2
    elif guest_logs.title()=="Add Vips" or guest_logs.title()=="Vip":
        add_VIP()
    #challenge 1.3
    elif guest_logs.title()=="Replace Guest" or guest_logs.title()=="Rep":
        replace()
    #challenge 1.4
    elif guest_logs.title()=="Display" or guest_logs.title()=="Display Guest List" or guest_logs.title()=="Dis":
        display_list()
    else:
        print("Terminating System...")
        break
