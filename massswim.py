

# while standorno is True:
#         try:
#             randinput = inputimeout(input(''), timeout = 15)
#             standorno = False
#         except TimeoutOccurred:
#             standorno = True
#         time.sleep(15)
#         standorno = True

swimmers = []

from inputimeout import inputimeout, TimeoutOccurred
from swim import get_inputstr, findnewtimes, get_the_set, difficulty_of_set_o_meter, startinfo, get_swimmer, save_swimmer, access_swimmer_vars, maxspeedofadisto
import threading
import time
import json
# import inspect

randinput = input("Enter 'help' for help, 'start' to start, 'disttime' for a time a dist, and 'back' to go back")

with open("swimmers.json", 'r') as f:
    SWIMMERS = json.load(f)

# def is_in_call_stack(func_name: str) -> bool:
#     return any(frame_info.function == func_name for frame_info in inspect.stack())

# def standput():
#     while True:
#         ifl = is_in_call_stack("input")
#         if is_in_call_stack("input") is False:
#             randinput = input('')
#             time.sleep(3)

# standputthread = threading.Thread(target=standput(), daemon=True)
# standputthread.start()

# input("aaa")

nswimmers = int(input("How many swimmers would you like to enter?"))

swimmer = []

def tryset(nswimmers: int, firstset):
    for r in range(nswimmers):
        validChecker = lambda names: names in SWIMMERS
        swimmername = get_inputstr("Name please: ")
        if validChecker(swimmername):
                
            pldistmetric = SWIMMERS[swimmername]['pldistmetric']
            sex = SWIMMERS[swimmername]['sex']
            vo2maxperkgperminute = SWIMMERS[swimmername]['vo2maxperkgperminute']
            bodyweightkg = SWIMMERS[swimmername]['bodyweightkg']
            [a2, b2, c2, d2, a1, b1, c1, d1, a3, b3, c3] = SWIMMERS[swimmername]['regressionvars']
            timeinseconds1 = SWIMMERS[swimmername]['timeinseconds1']
            timeinseconds2 = SWIMMERS[swimmername]['timeinseconds2']
            threshold1 = SWIMMERS[swimmername]['threshold1']
            threshold2 = SWIMMERS[swimmername]['threshold2']

            intensity,trigused,glycused,prcntanuseperrep,prcntmaxspeed,workrat,prcntanuseperrep_withrest,anglyc = difficulty_of_set_o_meter(get_the_set(firstset))
            #SOMETHING WEIRD WHY her under move till after you knwo set batch
            a2, b2, c2, d2, a1, b1, c1, d1, timeinseconds1, timeinseconds2, threshold1, threshold2, vo2maxperkgperminute, swimmername = findnewtimes(intensity,trigused,glycused,prcntanuseperrep,prcntmaxspeed,workrat,prcntanuseperrep_withrest,anglyc)
            save_swimmer(pldistmetric, sex, bodyweightkg, timeinseconds1, timeinseconds2, threshold1, threshold2, vo2maxperkgperminute, swimmername, a2, b2, c2, d2, a1, b1, c1, d1)
            return swimmername
        swimmername, pldistmetric, sex, vo2maxperkgperminute, bodyweightkg = startinfo()
        
        swimmertimes = input(f"Enter swimmer times in the order of; 50, 100, 200, 400/500, 800/1000, 1500(optional), 2000(optional), 5000(optional), 10000(optional):")
        swimmertimes.maketrans(",", " ")

        swimmertimes = [float(peices) for peices in swimmertimes.split()]



        fiftytime, onehundredtime, twohundredtime, fivehundredtime, onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime, tenthousandtime = get_swimmer(swimmertimes)
        
        
        intensity,trigused,glycused,prcntanuseperrep,prcntmaxspeed,workrat,prcntanuseperrep_withrest,anglyc = difficulty_of_set_o_meter(get_the_set(firstset))
        a2, b2, c2, d2, a1, b1, c1, d1, timeinseconds1, timeinseconds2, threshold1, threshold2, vo2maxperkgperminute, swimmername = findnewtimes(intensity,trigused,glycused,prcntanuseperrep,prcntmaxspeed,workrat,prcntanuseperrep_withrest,anglyc)
        save_swimmer(pldistmetric, sex, bodyweightkg, timeinseconds1, timeinseconds2, threshold1, threshold2, vo2maxperkgperminute, swimmername, a2, b2, c2, d2, a1, b1, c1, d1)
    return swimmername

isDone = "done"
r = -1

while isDone != "YES":
    r += 1
    firstset = input(f"What is the next set you will try in the format of: " \
    "reps, distance, time swam each rep, rest?(or enter nothing for now)")

    firstset.maketrans(",", " ")
    firstset = [float(peices) for peices in firstset.split()]

    tryset(nswimmers, get_the_set(firstset))
    
    isDone = input("Are you done?").upper()






