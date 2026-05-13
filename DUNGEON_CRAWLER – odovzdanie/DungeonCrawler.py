import tkinter as tk
import random as ran
import threading as t
import time as tm
from PIL import Image, ImageTk
import pygame as pg



zivoty_hrac = 100
zivoty_mob = 20
interval_utoku = 7
pismena = []
pouzite_slova = []
vybrate_slova = []
current_level = 0
stop_damage = None
damage_thread = None
heal_used = False
damage_potion_used = False
game_paused = False
sword_hit = pg.mixer.Sound("SwordHit.wav")



obrazky_cesty = [
    "obrazok1.png",
    "obrazok2.png",
    "obrazok3.png",
    "obrazok4.png",
    "obrazok5.png",
    "obrazok6.png",
    "obrazok7.png",
    "obrazok8.png",
    "obrazok9.png"
]


slovnik1 = [
    ["mama", "strom", "dom", "pes", "kvet", "trava", "zahrada", "voda"],
    ["autobus", "skola", "lavica", "ucitel", "ziak", "trieda", "chodba", "druzina"],
    ["mesto", "ulica", "park", "fontana", "cesta", "namestie", "obchod", "hrad"],
    ["strom", "list", "les", "koren", "vetva", "princ", "huby", "vlocka"],
    ["dom", "izba", "kuchyna", "okno", "dvere", "strecha", "balkon", "chodba"],
    ["pes", "macka", "sliepka", "kohut", "zajac", "krava", "osol"],
    ["kvet", "zahrada", "voda", "trava", "vcela", "motyl", "motor", "jadro"],
    ["stolicka", "stol", "tlaciaren", "oblecenie", "kvetinac", "postel", "radiator"],
    ["kukla", "lyze", "lopta", "branka", "hokejka", "prilba", "futbal"]
]



def damage_overtime():
    global zivoty_hrac
    while not stop_damage.is_set() and not game_paused:
        tm.sleep(interval_utoku)
        if stop_damage.is_set() or game_paused:
            break
        zivoty_hrac -= 5
        if zivoty_hrac <= 0:
            zivoty_hrac = 0
            break

def nahodne_pismena(slova):
    global zivoty_mob
    while True:
        vybrane = ran.sample(slova, min(5, len(slova)))
        sucet_dlzok = sum(len(slovo) for slovo in vybrane)
        if sucet_dlzok >= zivoty_mob:
            znaky = []
            for slovo in vybrane:
                znaky.extend(list(slovo))
            ran.shuffle(znaky)
            return znaky, vybrane

def mazanie_pismen(poskladane_slovo, pismena):
    nove_pismena = pismena.copy()
    for znak in poskladane_slovo:
        if znak in nove_pismena:
            nove_pismena.remove(znak)
    return nove_pismena

def nova_uroven():
    global zivoty_hrac, zivoty_mob, pismena, pouzite_slova, vybrate_slova, stop_damage, damage_thread
    global heal_used, damage_potion_used

    if stop_damage is not None:
        stop_damage.set()
        if damage_thread is not None:
            damage_thread.join()

    zivoty_hrac = 100
    zivoty_mob = 20 + current_level
    pouzite_slova = []
    heal_used = False
    damage_potion_used = False

    pismena, vybrate_slova = nahodne_pismena(slovnik1[current_level])
    if len(pismena) < 10:
        while len(pismena) < 10:
            pismena.extend(nahodne_pismena(slovnik1[current_level])[0])

    stop_damage = t.Event()
    damage_thread = t.Thread(target=damage_overtime, daemon=True)
    damage_thread.start()

def nacitaj_obrazok_podla_urovne():
    global photo, lbl_obrazok
    try:
        image = Image.open(obrazky_cesty[current_level])
        image = image.resize((400, 250), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(image)
        lbl_obrazok.config(image=photo)
        lbl_obrazok.image = photo
    except Exception as e:
        print("Chyba pri načítaní obrázka:", e)

def Graficke_Rozhranie():
    global entry_slovo, lbl_hrac_hp, lbl_mob_hp, lbl_pismena, lbl_sprava, root, btn_heal, btn_damage, lbl_obrazok, photo, lbl_uroven, btn_pause, explosion, lbl_explosion

    root = tk.Tk()
    root.geometry("900x600")
    root.title("Dungeon Crawler")

    root.config(bg="brown")
    
    explosion = ImageTk.PhotoImage(Image.open("explozia.png").resize((400, 250), Image.Resampling.LANCZOS))
    
    lbl_uroven = tk.Label(root, text=f"Úroveň: {current_level + 1}", font=("Arial", 14, "bold"), bg="brown")
    lbl_uroven.place(x=10, y=10)
    
    lbl_nazov= tk.Label(root,text="DUNGEON CRAWLER",font=("Papyrus", 22, "bold"),bg="brown")
    lbl_nazov.pack()

    lbl_obrazok = tk.Label(root, bg="white",relief="solid",bd=4)
    lbl_obrazok.place(x=250,y=70)
    nacitaj_obrazok_podla_urovne()

    status_frame = tk.Frame(root, width=120, height=100,bg="brown")
    status_frame.place(x=70, y=400)

    lbl_hrac_hp = tk.Label(status_frame, text="100", font=("Arial", 24, "bold"), bg="green", width=8, relief="solid")
    lbl_hrac_hp.pack(side="left", padx=5)

    btn_heal = tk.Button(status_frame, text="Heal", font=("Georgia", 16, "bold"),fg="green", command=heal_potion, relief="raised", bg="lightgrey", width=10)
    btn_heal.pack(side="left", padx=5)

    btn_damage = tk.Button(status_frame, text="Damage", font=("Georgia", 16, "bold"),fg="red", command=damage_potion, relief="raised", bg="lightgrey", width=10)
    btn_damage.pack(side="left", padx=5)

    lbl_mob_hp = tk.Label(status_frame, text="20", font=("Arial", 24, "bold"), bg="orange", width=8, relief="solid")
    lbl_mob_hp.pack(side="left", padx=5)

    lbl_sprava = tk.Label(root, text="", font=("Arial", 14,"bold"), fg="blue",bg="brown")
    lbl_sprava.place(x=250, y=350, width=400)

    entry_slovo = tk.Entry(root, font=("Arial", 16),relief="sunken",bd=8,bg="grey")
    entry_slovo.place(x=225, y=460, width=450,height=50)
    root.bind("<Return>", lambda event: kontrola_slova())

    pismena_frame = tk.Frame(root, bg="lightgray", pady=10,relief="raised",bd=8)
    pismena_frame.place(x=50, y=520, width=800)

    lbl_pismena = tk.Label(pismena_frame, text="", font=("Georgia", 16, "bold"), bg="lightgray")
    lbl_pismena.pack()
    
    btn_pause = tk.Button(root, text="⏸️", bg="lightgrey", relief="raised", width=3, height=1, font=("Arial", 12), command=pause_game)
    btn_pause.place(x=850, y=10)
    
    sword_btn = tk.Button(root, text="🗡", bg="lightgrey", relief="raised", width=3, height=1, font=("Arial", 14))
    sword_btn.place(x=750, y=75)
    
    fire_btn = tk.Button(root, text="🔥", bg="lightgrey", relief="raised", width=3, height=1, font=("Arial", 14))
    fire_btn.place(x=750, y=75 + 55)
    
    shadow_btn = tk.Button(root, text="🌀", bg="lightgrey", relief="raised", width=3, height=1, font=("Arial", 14))
    shadow_btn.place(x=750, y=75 + 55 * 2)
    
    lbl_explosion = tk.Label(root, bg="brown")
    lbl_explosion.place(x=250, y=70, width=400, height=250)
    
    lbl_explosion.config(image=None)
    lbl_explosion.lower()
    
    update_gui()
    root.protocol("WM_DELETE_WINDOW",ukonci_hru)
    root.mainloop()

def pause_game():
    global game_paused
    if game_paused:
        game_paused = False
        lbl_sprava.config(text="Pokračujete v hre!")
    else:
        game_paused = True
        lbl_sprava.config(text="Hra pozastavená!")

def update_gui():
    lbl_pismena.config(text=" ".join([p.upper() for p in pismena]))
    lbl_hrac_hp.config(text=str(zivoty_hrac))
    lbl_mob_hp.config(text=str(zivoty_mob))
    lbl_uroven.config(text=f"Úroveň: {current_level + 1}")

    if zivoty_hrac <= 0:
        lbl_sprava.config(text="Prehrali ste! Koniec hry.")
        return

    if zivoty_mob <= 0:
        lbl_sprava.config(text=f"Úroveň {current_level + 1} vyhraná! Čakám...")
        root.after(3000, dalsia_uroven)
        return

    root.after(100, update_gui)

def dalsia_uroven():
    global current_level
    current_level += 1
    if current_level >= len(slovnik1):
        lbl_sprava.config(text="Vyhrali ste celý dungeon!")
        return
    nova_uroven()
    nacitaj_obrazok_podla_urovne()
    lbl_sprava.config(text=f"Začína úroveň {current_level + 1}!")
    update_gui()

def kontrola_slova():
    global pismena, pouzite_slova, zivoty_mob

    slovo = entry_slovo.get().lower()
    if len(slovo) < 3:
        lbl_sprava.config(text="Slovo musí mať aspoň 3 písmená!")
    elif slovo in vybrate_slova and slovo not in pouzite_slova:
        zivoty_mob -= len(slovo)
        pismena = mazanie_pismen(slovo, pismena)
        pouzite_slova.append(slovo)
        sword_hit.play()
        zobraz_exploziu()
        lbl_sprava.config(text=f"Správne slovo: {slovo.upper()}")
    elif slovo in pouzite_slova:
        lbl_sprava.config(text="Toto slovo ste už použili!")
    else:
        lbl_sprava.config(text="Nesprávne slovo!")

    entry_slovo.delete(0, tk.END)

def heal_potion():
    global zivoty_hrac, heal_used
    if not heal_used:
        zivoty_hrac += 15
        if zivoty_hrac > 100:
            zivoty_hrac = 100
        heal_used = True
        lbl_sprava.config(text="Použili ste heal potion!")
    else:
        lbl_sprava.config(text="Heal potion už bol použitý.")

def damage_potion():
    global zivoty_mob, damage_potion_used
    if not damage_potion_used:
        zivoty_mob -= 2
        if zivoty_mob < 0:
            zivoty_mob = 0
        damage_potion_used = True
        lbl_sprava.config(text="Použili ste Damage Potion!")
    else:
        lbl_sprava.config(text="Damage Potion už bol použitý.")

def ukonci_hru():
    pg.mixer.music.stop()
    root.destroy()

def hraj_hudbu():
    pg.mixer.init()
    pg.mixer.music.load("hudba1.mp3")
    pg.mixer.music.play(-1)

def zobraz_exploziu():
    lbl_explosion.config(image=explosion)
    lbl_explosion.image = explosion
    lbl_explosion.lift()
    root.after(300, skryt_exploziu)

def skryt_exploziu():
    lbl_explosion.lower()

  
    
def Cela_Hra():
    hraj_hudbu()
    nova_uroven()
    Graficke_Rozhranie()

Cela_Hra()