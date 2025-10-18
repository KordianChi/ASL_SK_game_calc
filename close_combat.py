from tkinter import Label, BooleanVar, IntVar
from tkinter import Entry
from tkinter import Button, Radiobutton
from tkinter import END
from tkinter import Toplevel
from tkinter.ttk import Combobox, Checkbutton
from random import randint
from math import floor

class CloseCombat(Toplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title('Close Combat Table')
        self.geometry("940x670+10+10")
        
        self.attacker_number = 1
        self.defender_number = 1
        self.y_for_attacker = 40
        self.y_for_defender = 40
        self.attacker_data = []
        self.defender_data = []
        # self.clear_all_btn = Button(self, text='Clear all', command=self.clear)
        self.add_attacker_btn = Button(self, text='Add attacker',
                                       command=self.add_attacker)
        self.add_defender_btn = Button(self, text='Add defender',
                                       command=self.add_defender)
        
        self.calculate_btn = Button(self, text='Calculate',
                                       command=self.calculate)
        
        self.attacker_leader_lbl = Label(self, text='Att Leader:')
        self.attacker_leader_cbx = Combobox(self, values=('1','0', '-1', '-2'), width=2)
        self.attacker_leader_cbx.set('0')
        
        self.defender_leader_lbl = Label(self, text='Def Leader:')
        self.defender_leader_cbx = Combobox(self, values=('1','0', '-1', '-2'), width=2)
        self.defender_leader_cbx.set('0')

        # self.clear_all_btn(x=10, y=10)
        
        self.ambush_lbl = Label(self, text='Ambush:')
        self.ambush = IntVar()
        self.ambush.set(0)
        self.ambush_r1 = Radiobutton(self, text='no Ambush', variable=self.ambush, value=0)
        self.ambush_r2 = Radiobutton(self, text='vs Ambush', variable=self.ambush, value=1)
        self.ambush_r3 = Radiobutton(self, text='by Ambush', variable=self.ambush, value=-1)
        
        self.vs_broken = BooleanVar()
        self.vs_broken.set(False)
        self.vs_broken_chk = Checkbutton(self, text='vs Broken', variable=self.vs_broken)
        
        self.cx_lbl = Label(self, text='CX status:')
        self.cx = IntVar()
        self.cx.set(0)
        self.cx_r1 = Radiobutton(self, text='no CX', variable=self.cx, value=0)
        self.cx_r2 = Radiobutton(self, text='vs CX', variable=self.cx, value=-1)
        self.cx_r3 = Radiobutton(self, text='by CX', variable=self.cx, value=1)
        
        
        self.cc_result_lbl = Label(self, text='Close Combat Result:')
        self.cc_result_ent = Entry(self, width=9)
        self.cc_result_ent.insert(END, 'No Result')
        
        self.cc_dr_lbl = Label(self, text='Dice Roll Result:')
        self.cc_dr_ent = Entry(self, width=9)
        self.cc_dr_ent.insert(END, 'No Result')
        
        self.cc_drm_lbl = Label(self, text='DRM result:')
        self.cc_drm_ent = Entry(self, width=9)
        self.cc_drm_ent.insert(END, 'No Result')
        
        self.add_defender_btn.place(x=10, y=10)
        self.defender_leader_lbl.place(x=100, y=10)
        self.defender_leader_cbx.place(x=170, y=10)
        self.add_attacker_btn.place(x=210, y=10)
        self.attacker_leader_lbl.place(x=300, y=10)
        self.attacker_leader_cbx.place(x=370, y=10)
        self.ambush_lbl.place(x=410, y=10)
        self.ambush_r1.place(x=410, y=40)
        self.ambush_r2.place(x=410, y=70)
        self.ambush_r3.place(x=410, y=100)
        self.vs_broken_chk.place(x=410, y=130)
        self.cx_lbl.place(x=410, y=160)
        self.cx_r1.place(x=410, y=190)
        self.cx_r2.place(x=410, y=220)
        self.cx_r3.place(x=410, y=250)
        self.cc_result_lbl.place(x=10, y=280)
        self.cc_result_ent.place(x=130, y=280)
        self.cc_dr_lbl.place(x=190, y=280)
        self.cc_dr_ent.place(x=280, y=280)
        self.cc_drm_lbl.place(x=340, y=280)
        self.cc_drm_ent.place(x=410, y=280)
        self.calculate_btn.place(x=10, y=310)
        
        
    def add_attacker(self):
        
        attacker_lbl = Label(self, text=f'Attacker #{self.attacker_number}')
        attack_value_ent = Entry(self, width=5)
        attack_value_ent.insert(END, '0')
        
        attacker_pin = BooleanVar()
        attacker_pin.set(False)
        attacker_pin_chk = Checkbutton(self, text='Pinned', variable=attacker_pin)
    
        self.attacker_data.append([attacker_lbl, attack_value_ent, attacker_pin])
        
        attacker_lbl.place(x=210, y=self.y_for_attacker)
        attack_value_ent.place(x=300, y=self.y_for_attacker)
        attacker_pin_chk.place(x=340, y=self.y_for_attacker)
        
        self.attacker_number += 1
        self.y_for_attacker += 30
        
    def add_defender(self):
        
        defender_lbl = Label(self, text=f'Defender #{self.defender_number}')
        defender_value_ent = Entry(self, width=5)
        defender_value_ent.insert(END, '0')
        
        defender_pin = BooleanVar()
        defender_pin.set(False)
        defender_pin_chk = Checkbutton(self, text='Pinned', variable=defender_pin)
    
        self.defender_data.append([defender_lbl, defender_value_ent, defender_pin])
        
        defender_lbl.place(x=10, y=self.y_for_defender)
        defender_value_ent.place(x=100, y=self.y_for_defender)
        defender_pin_chk.place(x=140, y=self.y_for_defender)
        
        self.defender_number += 1
        self.y_for_defender += 30
    
    def calculate(self):
        
        att_value = 0
        for widgets in self.attacker_data:
            att_pinned_status = bool(widgets[2].get())
            att = int(widgets[1].get())
            if att_pinned_status:
                att_value = att_value + max(floor(att * 0.5), 1)
            else:
                att_value = att_value + int(att)
        
        def_value = 0
        for widgets in self.defender_data:
            defe_pinned_status = bool(widgets[2].get())
            defe = int(widgets[1].get())
            if defe_pinned_status:
                def_value = def_value + max(floor(defe * 0.5), 1)
            else:
                def_value = def_value + defe

        
        frac = max(min(att_value / def_value, 11), min(def_value / att_value, 9))
        if att_value < def_value:
            frac = -frac
        
        intervals_b = [-9, -8, -6, -4, -2, 1, 1.5, 2, 3, 4, 6, 8, 10, 11]
        if frac == 11:
           kill_number = 13
        else:
            for k in range(14):
                if frac < intervals_b[k]:
                    kill_number = k - 1
                    break
             
        drm = 0
        drm = drm - int(self.defender_leader_cbx.get())
        drm = drm + int(self.attacker_leader_cbx.get())
        drm = drm + self.cx.get()
        drm = drm + self.ambush.get()
        if self.vs_broken.get():
            drm = drm - 2
        red_dice = randint(1, 6)
        white_dice = randint(1, 6)
        dice_roll = red_dice + white_dice
        dr = dice_roll + drm
        
        self.cc_drm_ent.delete(0, 'end')
        self.cc_drm_ent.insert(END, drm)
        self.cc_dr_ent.delete(0, 'end')
        self.cc_dr_ent.insert(END, dice_roll)
        
        if dr <= kill_number:
            self.cc_result_ent.delete(0, 'end')
            self.cc_result_ent.insert(END, "Kill")
        else:
            self.cc_result_ent.delete(0, 'end')
            self.cc_result_ent.insert(END, 'No Result')