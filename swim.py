


#     similarity1 = max(
#         possmatches,
#         key = lambda weights: SequenceMatcher(None, theinput, possmatches).ratio() >= 0.66
#     )

#     similarity = SequenceMatcher(None, theinput, similarity1).ratio()

#     while similarity < 0.66:
#         print("Unacceptable answer")
#         theinput = input(inputquestion).upper()
#         similarity1 = max(
#             possmatches,
#             key = lambda weights: SequenceMatcher(None, theinput, possmatches).ratio() >= 0.66
#             )
        
#         similarity = SequenceMatcher(None, theinput, similarity1).ratio()

zero = 0.0

import numpy as np
import json
import builtins
from functools import wraps

# from difflib import SequenceMatcher

history = []

def inputo(strforinput: str, histreturn = False):
    history.append(strforinput)
    strvar = input(strforinput)
    if not histreturn:
        return strvar
    return strvar, history

def back():
    r = 1
    var = inputo(history[len(history)]).lower()
    history.remove(history[len(history)])
    while var == "back":
        r += 1
        var = inputo(history[len(history)-r]).lower()
        history.remove(history[len(history)-r])
        

        if r >= len(history):
            print("Can't go back anymore")
            return
    r = 1
    return var
history = ["a", "b", "c", "d", "d"]








def maxspeedofadisto(distA: int, a1:float, b1:float, c1:float, d1:float, a2:float, b2:float, c2:float, d2:float, a3 = '', b3 = '', c3 = ''):
    if distA > 500:
        maxspeedatdistA = a2*distA**3+b2*distA**2+c2*distA+d2
    if distA <= 500:
        maxspeedatdistA = a1*distA**3+b1*distA**2+c1*distA+d1
    else:
        maxspeedatdistA = a3*distA**2+b3*distA+c3
    return maxspeedatdistA


with open("swimmers.json", 'r') as f:
    SWIMMERS = json.load(f)

def access_swimmer_vars(whichswimmer: str):
    return SWIMMERS[whichswimmer]['regressionvars']

def get_inputstr(inputquestion: str, possmatches = [], newInput = "goofy", forboth = False):
    if newInput == "goofy":
        newInput = inputo(inputquestion).upper()
        return newInput
    newInput = inputo(inputquestion).upper()
    possmatches += ["HELP", "BACK", "START", "DISTTIME"]
    if newInput == "HELP":
        pass

    if newInput == "DISTTIME":
        whichswimmer = inputo("What swimmer?").upper()
        askdist = inputo("What distance?").upper()
        a1, b1, c1, d1, a2, b2, c2, d2 = access_swimmer_vars(whichswimmer)
        print(maxspeedofadisto(askdist, a1, b1, c1, d1, a2, b2, c2, d2))

    if newInput == "START":
        pass

    if newInput == "BACK":
        back()

    if possmatches == ["HELP", "BACK", "START", "DISTTIME"]:
        return newInput
    
    validChecker = lambda ci: ci in possmatches

    goodnow = False
    while not goodnow:
        newInput = inputo(inputquestion).upper()
        if validChecker(newInput):
            goodnow = True
        if forboth == True:
            goodnow = True

    if forboth == True:
        return newInput, goodnow
    else:
        return newInput


def get_inputfloat(inputquestion: str, istimeval = False, forboth = False):

    goodnow = False
    
    if istimeval == True:

        while goodnow == False:
            try:
                newInput = inputo(inputquestion).upper()
                if newInput == "HELP":
                        pass
                    
                if newInput == "DISTTIME":
                        whichswimmer = inputo("What swimmer?").upper()
                        askdist = inputo("What distance?").upper()
                        a1, b1, c1, d1, a2, b2, c2, d2 = access_swimmer_vars(whichswimmer)
                        print(maxspeedofadisto(askdist, a1, b1, c1, d1, a2, b2, c2, d2))
                
                if newInput == "START":
                        pass
                    
                if newInput == "BACK":
                        back()
                newInput.maketrans(":;", "  ")
                newInput = [float(peices) for peices in newInput.split()]
                
                if type(newInput[0]) is float and type(newInput[1]) is float and type(newInput[2]) is float:
                    return newInput
            except (TypeError, ValueError):
                if forboth == True:
                    return newInput, goodnow
                newInput = inputo(inputquestion).upper()
                newInput.maketrans(":;", "  ")
                
                newInput = [int(peices) for peices in newInput.split()]
                if type(newInput[0]) is float and type(newInput[1]) is float and type(newInput[2]) is float:
                    return newInput
            if forboth == True:
                goodnow = True
    
        return newInput

    if istimeval == False:
        
        while goodnow is False:
            try:
                newInput = float(inputo(inputquestion).upper())
                if type(newInput) is float:
                    return newInput
            except (TypeError, ValueError):
                if forboth == True:
                    return newInput, goodnow
                newInput = inputo(inputquestion).upper()
                if type(newInput) is float:
                    return newInput
            if forboth == True:
                goodnow = True
        return newInput

def get_inputboth(inputquestion: str, stringcheck: list, istimeval = False):
    goodnow = False
    while goodnow is False:
        newInput, goodnow = get_inputfloat(inputquestion, istimeval, True)
        if goodnow == False:
            newInput, goodnow = get_inputstr(inputquestion, stringcheck, newInput, True)

    return newInput

def hhmmss_to_sss(inputtedtime: str):
    inputtedtime = f'{int(inputtedtime)}'
    inputtedtime = inputtedtime.replace(":;", "  ")
    #does noyt ave replace attruobute this float
    
    
    totaltime = [int(peices) for peices in inputtedtime.split()]

    # totaltime = []
    # for peices in inputtedtime.split():
    # totaltime.append(int(peices))
    if len(totaltime) == 3:
        hours = totaltime[0]
        minutes = totaltime[1]
        seconds = totaltime[2]
        timeseconds = float((3600*hours)+(60*minutes)+seconds)
        return timeseconds
    elif len(totaltime) == 2:
        hours = 0
        minutes = totaltime[0]
        seconds = totaltime[1]
        timeseconds = float((3600*hours)+(60*minutes)+seconds)
        return timeseconds
    elif len(totaltime) == 1:
        hours = 0
        minutes = 0
        seconds = totaltime[0]
        timeseconds = float((3600*hours)+(60*minutes)+seconds)
        return timeseconds
    else:
        print("WTF?")

def get_times(pldistmetric: str):
        if pldistmetric == "SCY":
            fvht = "five hundred"
            ovht = "one thousand"
        else:
            fvht = "four hundred"
            ovht = "eight hundred"

        fiftytime = get_inputfloat("What is your fifty time?")
    
        onehundredtime = get_inputfloat("What is your one hundred time?")
        
        twohundredtime = get_inputfloat("What is your two hundred time?")
    
        fivehundredtime = get_inputfloat(f"What is your {fvht}time?")
        
        onethousandtime = get_inputfloat(f"What is your {ovht}time?")
        

        fifteenhundredtime = get_inputboth("What is your fifteen hundred time? Enter 'NO' if you don't know", ["NO"])
        twothousandtime = get_inputboth("What is your two thousand time? Enter 'NO' if you don't know", ["NO"])
        fivethousandtime = get_inputboth("What is your five thousand time? Enter 'NO' if you don't know", ["NO"])
        tenthousandtime = get_inputboth("What is your ten thousand time? Enter 'NO' if you don't know", ["NO"])



        if fifteenhundredtime == "NO":
            fifteenhundredtime = (((1.02013422819*(onethousandtime/10))*5)+onethousandtime)
        if twothousandtime == "NO":
            twothousandtime = (((1.02013422819*(fifteenhundredtime/15))*5)+fifteenhundredtime)
        if fivethousandtime == "NO":
            fivethousandtime = (((1.02941176471*(twothousandtime/20))*30)+twothousandtime)
        if tenthousandtime == "NO":
            tenthousandtime = ((1.05825242718*fivethousandtime)+fivethousandtime)


        return fiftytime, onehundredtime, twohundredtime, fivehundredtime, onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime, tenthousandtime

def startinfo(swimmerfactlist = []):
    swimmername = get_inputstr("Name")
    pldistmetric = get_inputstr("Pool distance metric", ["LCM", "SCY", "SCM"])
    sex = get_inputstr("Sex", ["MALE", "FEMALE"])
    vo2maxperkgperminute = get_inputfloat("VO2 max")
    bodyweightkg = get_inputfloat("Weight")
    kgorlbs = get_inputstr("kg, or Lbs", ["KILOGRAMS", "KG", "POUNDS", "LBS", "KILOS"])
    if kgorlbs == "POUNDS" or "LBS":
        bodyweightkg = float(bodyweightkg)*0.45359237
    swimmerfactlist = swimmername, pldistmetric, sex, vo2maxperkgperminute, bodyweightkg
    
    if len(swimmerfactlist) == 5:
        return swimmername, pldistmetric, sex, vo2maxperkgperminute, bodyweightkg
    elif len(swimmerfactlist) < 5:

        if len(swimmerfactlist) < 6:
            #NAME

            swimmername = get_inputstr("What is their name?")

        if len(swimmerfactlist) < 5:
            #Poollengthhmetric

            pldistmetric = get_inputstr("Which pool distance are you most accustomed to? LCM, SCY, or SCM?", ["LCM", "SCY", "SCM"])
        if len(swimmerfactlist) < 4:  
            #GENDER/SEX

            sex = get_inputstr("What biological sex do you identify most closely with? Male or Female?", ["MALE", "FEMALE"] )
        if len(swimmerfactlist) < 3:
            #VO2MAX

            vo2maxperkgperminute = get_inputfloat("What is your VO2 maximum in ml/kg/min?")
        if len(swimmerfactlist) < 2:
            #WEIGHT

            bodyweightkg = get_inputfloat(f"What is your body weight in preferred units(kg, lbs)?")
            kgorlbs = get_inputstr("Is your body weight in pounds or kilograms?", ["KILOGRAMS", "KG", "POUNDS", "LBS", "KILOS"])
        
        if kgorlbs == "POUNDS" or "LBS":
            bodyweightkg = float(bodyweightkg)*0.45359237

    return pldistmetric, sex, vo2maxperkgperminute, bodyweightkg, swimmername

def get_swimmer(swimmertimes = []):
    pldistmetric, sex, vo2maxperkgperminute, bodyweightkg, swimmername = startinfo()
    if swimmertimes != [] and len(swimmertimes) == 8:
        fiftytime, onehundredtime, twohundredtime, fivehundredtime, onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime, tenthousandtime = swimmertimes
    else:
        fiftytime, onehundredtime, twohundredtime, fivehundredtime, onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime, tenthousandtime = get_times(pldistmetric)
    return fiftytime, onehundredtime, twohundredtime, fivehundredtime, onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime, tenthousandtime

def get_wr(pldistmetric: str):
    pldistmetric, sex, vo2maxperkgperminute, bodyweightkg = startinfo()
    if pldistmetric == "SCY" and sex == "FEMALE":
        WR50 = 20.37
        WR100 = 44.71
        WR200 = 99.1
        WR500 = 274.06

        WR1000 = 539.65
        WR1500 = 899.62
        WR5000 = 3472.9
        WR10000 = 6992.1

    elif pldistmetric == "SCY" and sex == "MALE":
        WR50 = 17.63
        WR100 = 39.83
        WR200 = 98.33
        WR500 = 242.31

        WR1000 = 517.83
        WR1500 = 846.88
        WR5000 = 3089.3
        WR10000 = 6264

    elif pldistmetric == "LCM" and sex == "FEMALE":
        WR50 = 23.19
        WR100 = 51.68
        WR200 = 112.23
        WR500 = 234.18

        WR1000 = 484.12
        WR1500 = 920.48
        WR5000 = 3472.9
        WR10000 = 6992.1

    elif pldistmetric == "LCM" and sex == "MALE":
        WR50 = 20.88
        WR100 = 46.4
        WR200 = 102
        WR500 = 452.12

        WR1000 = 219.96
        WR1500 = 866.79
        WR5000 = 3472.9
        WR10000 = 6992.1

    elif pldistmetric == "SCM" and sex == "FEMALE":
        WR50 = 22.57
        WR100 = 49.47
        WR200 = 109.36
        WR500 = 229.35

        WR1000 = 471.7
        WR1500 = 908.24
        WR5000 = 3472.9
        WR10000 = 6992.1

    elif pldistmetric == "SCM" and sex == "MALE":
        WR50 = 19.9
        WR100 = 44.64
        WR200 = 98.42
        WR500 = 211.81

        WR1000 = 440.46
        WR1500 = 846.88
        WR5000 = 3472.9
        WR10000 = 6992.1
    return WR50, WR100, WR200, WR500, WR1000, WR1500, WR5000, WR10000

def get_the_set(setlist = ""):
    fiftytime, onehundredtime, twohundredtime, fivehundredtime, onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime, tenthousandtime = get_swimmer()

    if setlist != []:
        setlist.maketrans("_ hh:mm:ss", "")
        setlist.maketrans("x@", " ")
        setlist = [float(peices) for peices in setlist.translate(setlist).split()]
        
        try:
            list(setlist)
        except (ValueError, TypeError):
            pass
        try:
            if len(setlist) == 4:
                reps, dist, timeperswimrep, restperep = setlist
        except (TypeError, ValueError):
            pass
    else:
        #MAXDIST

        maxdist = ((13992/(onethousandtime/2))*1.026328)*500

        #NUMBEROFREPS

        reps = get_inputfloat("____ x ________ @ _hh:mm:ss_ @ _hh:mm:ss_")

        #DISTANCE EACH REP

        dist = get_inputfloat(f"{reps} x ________ @ _hh:mm:ss_ @ hh:mm:ss_")

        #TIMESWIMMING

        timeperswimrep = hhmmss_to_sss(get_inputfloat(f"{reps} x {dist} @ _hh:mm:ss_ @ _hh:mm:ss_", True))

        #DIFFERENTPACEATSTARTANDEND

        thepaceenteredstart = get_inputboth("Is the pace at the start different from the end of each rep? If not enter 'NO'. " \
        "If so enter the start 50 pace:", ["NO"], True)
        if thepaceenteredstart == 'NO':
            firstfiftytime = (timeperswimrep/dist)*50
            lastfiftytime = (timeperswimrep/dist)*50

        else:
            lastfiftytime = get_inputfloat("Enter the end 50 pace:")

        #RESTTIME

        restperep = hhmmss_to_sss(get_inputfloat(f"{reps} x {dist} @ {timeperswimrep} @ hh:mm:ss", True))
    return maxdist, reps, dist, restperep, timeperswimrep, lastfiftytime, firstfiftytime

def speedfit():
    fiftytime, onehundredtime, twohundredtime, fivehundredtime, onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime, tenthousandtime = get_swimmer()
    maxdist = ((13992/(onethousandtime/2))*1.026328)*500
    maxdist, reps, dist, restperep, timeperswimrep, lastfiftytime, firstfiftytime = get_the_set()
    distanceinyards1 = np.array([50, 100, 200, 500])
    timeinseconds1 = np.array([fiftytime, onehundredtime, twohundredtime, fivehundredtime])

    distanceinyards2 = np.array([1000, 1500, 2000, 5000])
    timeinseconds2 = np.array([onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime])

    distanceinyards3 = np.array([5000, 10000, maxdist])
    timeinseconds3 = np.array([fivethousandtime, tenthousandtime, 19999])

    a1, b1, c1, d1 = np.polyfit(distanceinyards1, timeinseconds1, 3)

    a2, b2, c2, d2 = np.polyfit(distanceinyards2, timeinseconds2, 3)

    a3, b3, c3 = np.polyfit(distanceinyards2, timeinseconds2, 2)
    return a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3

def maxspeedofadist(distA: int):
        a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3 = speedfit()

        if distA > 500:
            maxspeedatdistA = a2*distA**3+b2*distA**2+c2*distA+d2
        if distA <= 500:
            maxspeedatdistA = a1*distA**3+b1*distA**2+c1*distA+d1
        else:
            maxspeedatdistA = a3*distA**2+b3*distA+c3
        return maxspeedatdistA

def prcntanforenergyatdist(distance: int):
        if distance <=700:
            prcntfren = -(1.19973*10**-8)*distance**3+(0.000016288*distance**2)-(0.00687405*distance)+0.970363
        else:
            prcntfren = 0.0085
        return prcntfren

# threshold2 = maxspeedofadist(50)/(fivehundredtime/10)
# threshold1 = maxspeedofadist(50)/(onethousandtime/20)

def difficulty_of_set_o_meter(aset:dict):
    a2, b2, c2, d2, a1, b1, c1, d1, timeinseconds1, timeinseconds2, threshold1, threshold2, vo2maxperkgperminute = findnewtimes()
    fiftytime, onehundredtime, twohundredtime, fivehundredtime, onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime, tenthousandtime = get_swimmer()

    maxdist, reps, dist, restperep, timeperswimrep, lastfiftytime, firstfiftytime = get_the_set()
    reps, dist, restperep, timeperswimrep, lastfiftytime, firstfiftytime = aset.values()

    e = maxspeedofadist(dist)-maxspeedofadist(dist-50)


    prcntanuseperrep = ((((((maxspeedofadist(50)/firstfiftytime)-threshold1)/(1-threshold1))+((((maxspeedofadist(dist)-maxspeedofadist(dist-50))/lastfiftytime)-threshold1)/(1-threshold1)))*timeperswimrep)/2)/((((((maxspeedofadist(50)/e)-threshold1))/(1-threshold1))+1)*120)
    if prcntanuseperrep < 0:
        prcntanuseperrep = 0
    if prcntanuseperrep > 1:
        prcntanuseperrep = 1

    prcntmaxspeed = ((maxspeedofadist(50)/50)/(timeperswimrep/dist))**3

    maxpretrigdist = (6008/(onethousandtime-fivehundredtime))*500

    avgdistwithan = reps*prcntanuseperrep*dist*((((0.69+prcntanforenergyatdist(150))/2)+(prcntanforenergyatdist(dist)))/2)

    pass
    test = timeperswimrep/dist
    anglyc = (prcntanuseperrep*dist*reps*(timeperswimrep/dist))/5400
    if anglyc > 1:
        anglyc = 1
    
    prcntanuseperrep = ((((((maxspeedofadist(50)/firstfiftytime)-threshold1)/(1-threshold1))+((((maxspeedofadist(dist)-maxspeedofadist(dist-50))/lastfiftytime)-threshold1)/(1-threshold1)))*timeperswimrep)/2)/((((((maxspeedofadist(50)/e)-threshold1))/(1-threshold1))+1)*120)
    if prcntanuseperrep < 0:
        prcntanuseperrep = 0

    prcntanuseperrep_withrest = (prcntanuseperrep-((1/180)*restperep))
    if prcntanuseperrep_withrest < 0:
        prcntanuseperrep_withrest = 0

    workrat = timeperswimrep/(timeperswimrep+restperep)

    glycused = ((dist*reps)-avgdistwithan)/maxpretrigdist
    if glycused < 0:
        glycused = 0

    trigused = ((dist*reps)-maxpretrigdist)/maxdist
    if trigused < 0:
        trigused = 0
    pass

    intensity = ((trigused+glycused+prcntanuseperrep+prcntanuseperrep_withrest+prcntmaxspeed+workrat+anglyc)/7)*100
    return intensity,trigused,glycused,prcntanuseperrep,prcntmaxspeed,workrat,prcntanuseperrep_withrest,anglyc

# print(intensity, 'this is it')

def findnewtimes(intensity:float, trigused:float, glycused:float, prcntanuseperrep:float, prcntmaxspeed:float, workrat:float, prcntanuseperrep_withrest:float,anglyc:float):
    pldistmetric, sex, vo2maxperkgperminute, bodyweightkg, swimmername = startinfo()
    WR50, WR100, WR200, WR500, WR1000, WR1500, WR5000, WR10000 = get_wr(pldistmetric)
    maxdist, reps, dist, restperep, timeperswimrep, lastfiftytime, firstfiftytime = get_the_set()
    intensity,trigused,glycused,prcntanuseperrep,prcntmaxspeed,workrat,prcntanuseperrep_withrest,anglyc = difficulty_of_set_o_meter(theset.keys())
    theset = {reps:reps, dist:dist, restperep:restperep, timeperswimrep:timeperswimrep, lastfiftytime:lastfiftytime, firstfiftytime:firstfiftytime}

    def supportmatch():
        

        optthreshset = [0.049, 0, 0.65, 0.075, 0.05, threshold2, 0.84]

        optanset = [1, 0, 0.01, 0.875, 0.05, threshold2*1.045103, 0.305]

        optaerset = [0, 1, 1, 0, 0, threshold1/(1.01**(1/3)), 0.91]

        optvo2set = [0.14222, 0, 0.08888, 0.8, 0.15, 0.95, 0.622]


                        # anglyc,trig,glyc,prcntanuseperrep,withrest,prcntmaxspeed,workrat
        optthreshsetrangebot = [0, 0, 0.05, 0, 0, threshold1, 0.75]
        optthreshsetrangetop = [0.1, 0, 1, 0.1, 0.75, (threshold2*1.045103), 0.9]


                        # anglyc,trig,glyc,prcntanuseperrep,withrest,prcntmaxspeed,workrat
        optansetrangebot = [0, 0, 0, 0.1166666, 0, threshold2, 0.21]
        optansetrangetop = [1, 1, 1, 1, 0.5, 1, 0.76]


                        # anglyc,trig,glyc,prcntanuseperrep,withrest,prcntmaxspeed,workrat
        optaersetrangebot = [0, 0, 0, 0, 0, (2/3), 0.21]
        optaersetrangetop = [1, 1, 1, 1, 1, threshold2, 1]

                        # anglyc,trig,glyc,prcntanuseperrep,withrest,prcntmaxspeed,workrat
        optvo2setrangebot = [0.0088888, 0, 0, 0, 0, 0.9, 0.21]
        optvo2setrangetop = [1, 0, 0.3, 1, 0.25, 1, 0.8]

        return optaerset, optanset, optthreshset, optvo2set, optvo2setrangebot, optvo2setrangetop, optthreshsetrangebot, optthreshsetrangetop, optaersetrangebot, optaersetrangetop, optansetrangebot, optansetrangetop
    optaerset, optanset, optthreshset, optvo2set, optvo2setrangebot, optvo2setrangetop, optthreshsetrangebot, optthreshsetrangetop, optaersetrangebot, optaersetrangetop, optansetrangebot, optansetrangetop = supportmatch()

    def matchcheck(optval:float, realval:float, rangebot:float, rangetop:float):
        matchlvl = 0
        if (realval-optval) == 0:
            matchlvl = 1
        if (realval-optval) > 0:
            matchlvl = ((rangetop-optval)-(realval-optval))/(rangetop-optval)
        if (realval-optval) < 0:
            matchlvl = ((rangebot-optval)-(realval-optval))/(rangebot-optval)
        if matchlvl < 0:
            matchlvl = 0
        return matchlvl

    distanceinyardswr1 = np.array([1000, 1500, 5000, 10000])
    timeinsecondswr1 = np.array([WR1000, WR1500, WR5000, WR10000])
    awr1, bwr1, cwr1, dwr1 = np.polyfit(distanceinyardswr1, timeinsecondswr1, 3)

    distanceinyardswr2 = np.array([50, 100, 200, 500])
    timeinsecondswr2 = np.array([WR50, WR100, WR200, WR500])
    awr2, bwr2, cwr2, dwr2 = np.polyfit(distanceinyardswr2, timeinsecondswr2, 3)



    def WRatdist(wrdist: int):
        if wrdist > 500:
            wratthedist = awr1*wrdist**3+bwr1*wrdist**2+cwr1*wrdist+dwr1
        else:
            wratthedist = awr2*wrdist**3+bwr2*wrdist**2+cwr2*wrdist+dwr2
        return wratthedist


    # 0anglyc,1trig,2glyc,3prcntanuseperrep,4withrest,5prcntmaxspeed,6workrat

    matches1 = []
    matches2 = []
    matches3 = []
    matches4 = []

    r1 = -1
    r2 = -1
    r3 = -1
    r4 = -1

    matchparts = [anglyc, trigused, glycused, prcntanuseperrep, prcntanuseperrep_withrest, prcntmaxspeed, workrat]

    def maximprov(odist: int):
            maximp = 0.019*(((maxspeedofadist(odist))/(WRatdist(odist)))/2)*(maxspeedofadist(odist))
            return maximp

    def prcntanforenatdisttot(thedist: int):
        thedist1 = 0
        prcntanforenergyatdisttotal1 = 0
        for dist in range(0, thedist):
            thedist1 = thedist1+1
            prcntanforenergyatdisttotal1 += prcntanforenergyatdist(thedist1)
            prcntanforenergyatdisttotal1 = prcntanforenergyatdisttotal1/thedist1
        return prcntanforenergyatdisttotal1


    def setimprovfrnewtimes(matchparts):

        while r1 < 6:
            r1 = r1+1
            matchesA = matchcheck(optthreshset[r1],matchparts[r1],optthreshsetrangebot[r1],optthreshsetrangetop[r1])
            matches1.append(matchesA)
        while r2 < 6:
            r2 = r2+1
            matchesA = matchcheck(optanset[r2],matchparts[r2],optansetrangebot[r2],optansetrangetop[r2])
            matches2.append(matchesA)
        while r3 < 6:
            r3 = r3+1
            matchesA = matchcheck(optaerset[r3],matchparts[r3],optaersetrangebot[r3],optaersetrangetop[r3])
            matches3.append(matchesA)
        while r4 < 6:
            r4 = r4+1
            matchesA = matchcheck(optvo2set[r4],matchparts[r4],optvo2setrangebot[r4],optvo2setrangetop[r4])
            matches4.append(matchesA)



        vo2match = 1

        for matchys in matches4:
            vo2match += matchys
        vo2match = vo2match/7



        distanceinyards1 = []
        timeinseconds1 = []

        distanceinyards2 = []
        timeinseconds2 = []


        prcntgainsvo2 = -((9.92593*10**-10)*maxspeedofadist(50)**4)+((1.19852*10**-7)*maxspeedofadist(50)**3)-0.0000052063*maxspeedofadist(50)**2+(0.0000975148*maxspeedofadist(50))-0.000666667

        vo2maxperkgperminute = (prcntgainsvo2+1)*vo2maxperkgperminute

        subdist = 0
        while subdist <= 10000:
            if subdist == 0 or subdist == 50:
                subdist = subdist+50
                newmaxpeed = (((((((((((intensity/100)*vo2match*prcntgainsvo2*dist*reps*bodyweightkg*vo2maxperkgperminute)/60)*0.0163326318)/4.184)+(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))/(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))**(1/3))*(subdist/maxspeedofadist(subdist)))**-1)*subdist)
                    
                distanceinyards1.append(subdist)
                timeinseconds1.append(newmaxpeed)
                    
                distanceinyards2.append(subdist)
                timeinseconds2.append(newmaxpeed)

            elif subdist == 100:
                subdist = subdist+100
                newmaxpeed = (((((((((((intensity/100)*vo2match*prcntgainsvo2*dist*reps*bodyweightkg)/60)*0.0163326318)/4.184)+(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))/(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))**(1/3))*(subdist/maxspeedofadist(subdist)))**-1)*subdist)
                
                distanceinyards1.append(subdist)
                timeinseconds1.append(newmaxpeed)

                distanceinyards2.append(subdist)
                timeinseconds2.append(newmaxpeed)
            elif subdist == 200:
                subdist = subdist+300
                newmaxpeed = (((((((((((intensity/100)*vo2match*prcntgainsvo2*dist*reps*bodyweightkg)/60)*0.0163326318)/4.184)+(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))/(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))**(1/3))*(subdist/maxspeedofadist(subdist)))**-1)*subdist)
                    
                distanceinyards1.append(subdist)
                timeinseconds1.append(newmaxpeed)
            
                distanceinyards2.append(subdist)
                timeinseconds2.append(newmaxpeed)
            elif subdist == 500:
                subdist = subdist+500
                newmaxpeed = (((((((((((intensity/100)*vo2match*prcntgainsvo2*dist*reps*bodyweightkg)/60)*0.0163326318)/4.184)+(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))/(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))**(1/3))*(subdist/maxspeedofadist(subdist)))**-1)*subdist)
                        
                distanceinyards1.append(subdist)
                timeinseconds1.append(newmaxpeed)
                
                distanceinyards2.append(subdist)
                timeinseconds2.append(newmaxpeed)
            elif subdist == 1000:
                subdist = subdist+500
                newmaxpeed = (((((((((((intensity/100)*vo2match*prcntgainsvo2*dist*reps*bodyweightkg)/60)*0.0163326318)/4.184)+(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))/(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))**(1/3))*(subdist/maxspeedofadist(subdist)))**-1)*subdist)
                                
                distanceinyards1.append(subdist)
                timeinseconds1.append(newmaxpeed)
                        
                distanceinyards2.append(subdist)
                timeinseconds2.append(newmaxpeed)
            elif subdist == 1500:
                subdist = subdist+3500
                newmaxpeed = (((((((((((intensity/100)*vo2match*prcntgainsvo2*dist*reps*bodyweightkg)/60)*0.0163326318)/4.184)+(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))/(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))**(1/3))*(subdist/maxspeedofadist(subdist)))**-1)*subdist)
                                    
                distanceinyards1.append(subdist)
                timeinseconds1.append(newmaxpeed)
                            
                distanceinyards2.append(subdist)
                timeinseconds2.append(newmaxpeed)
            else:
                subdist = subdist+5000
                newmaxpeed = (((((((((((intensity/100)*vo2match*prcntgainsvo2*dist*reps*bodyweightkg)/60)*0.0163326318)/4.184)+(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))/(((vo2maxperkgperminute*bodyweightkg)/60)/4.184))**(1/3))*(subdist/maxspeedofadist(subdist)))**-1)*subdist)
                        
                distanceinyards1.append(subdist)
                timeinseconds1.append(newmaxpeed)
                
                distanceinyards2.append(subdist)
                timeinseconds2.append(newmaxpeed)

        distanceinyards1 = np.array(distanceinyards1)
        timeinseconds1 = np.array(timeinseconds1)

        a1, b1, c1, d1 = np.polyfit(distanceinyards1, timeinseconds1, 3)

        distanceinyards2 = np.array(distanceinyards2)
        timeinseconds2 = np.array(timeinseconds2)

        a2, b2, c2, d2 = np.polyfit(distanceinyards2, timeinseconds2, 3)


        fiftytime = timeinseconds1(0)
        onehundredtime = timeinseconds1(1)
        twohundredtime = timeinseconds1(2)
        fivehundredtime = timeinseconds1(3)

        onethousandtime = timeinseconds2(0)
        fifteenhundredtime = timeinseconds2(1)
        fivethousandtime = timeinseconds2(2)
        tenthousandtime = timeinseconds2(3)



        threshmatch = 0
        anmatch = 0
        aermatch = 0


        for matchys in matches1:
            threshmatch += matchys
        threshmatch = threshmatch/7

        for matchys in matches2:
            anmatch += matchys
        anmatch = anmatch/7

        for matchys in matches3:
            aermatch += matchys
        aermatch = aermatch/7


        threshold2 = maxspeedofadist(50)/(((((maxspeedofadist(50)/50)/threshold2)*50)-((maximprov(500)*(1-prcntanforenatdisttot(1000)))*threshmatch*(intensity/100)))/(5*(1-prcntanforenatdisttot(500))))

        threshold1 = maxspeedofadist(50)/(((((maxspeedofadist(50)/50)/threshold1)*50)-((maximprov(1000)*(1-prcntanforenatdisttot(1000)))*aermatch*(intensity/100)))/(10*(1-prcntanforenatdisttot(1000))))




        timeinseconds1 = []
        timeinseconds2 = []

        timeinseconds1.append(maxspeedofadist(50)-(maximprov(50)*anmatch*(intensity/100)))
        timeinseconds1.append(maxspeedofadist(100)-(maximprov(100)*anmatch*(intensity/100)))
        timeinseconds1.append(maxspeedofadist(200)-(maximprov(200)*((anmatch+threshmatch)/2)*(intensity/100)))
        timeinseconds1.append(maxspeedofadist(500)-(maximprov(500)*threshmatch*(intensity/100)))

        a1, b1, c1, d1 = np.polyfit(distanceinyards1, timeinseconds1, 3)

        # BIG CHANGES NEEDED IN timeinseconds1 and timeinseconds2 using new vo2, new lt1, lt2, and max speed and anmax

        timeinseconds2.append(maxspeedofadist(1000)-(maximprov(1000)*((aermatch+threshmatch)/2)*(intensity/100)))
        timeinseconds2.append(maxspeedofadist(1500)-(maximprov(1500)*aermatch*(intensity/100)))
        timeinseconds2.append(maxspeedofadist(5000)-(maximprov(5000)*aermatch*(intensity/100)))
        timeinseconds2.append(maxspeedofadist(10000)-(maximprov(10000)*aermatch*(intensity/100)))

        fiftytime = timeinseconds1(0)
        onehundredtime = timeinseconds1(1)
        twohundredtime = timeinseconds1(2)
        fivehundredtime = timeinseconds1(3)
        
        onethousandtime = timeinseconds2(0)
        fifteenhundredtime = timeinseconds2(1)
        fivethousandtime = timeinseconds2(2)
        tenthousandtime = timeinseconds2(3)

        a2, b2, c2, d2 = np.polyfit(distanceinyards2, timeinseconds2, 3)
        return a2, b2, c2, d2, a1, b1, c1, d1, timeinseconds1, timeinseconds2, threshold1, threshold2, vo2maxperkgperminute
    a2, b2, c2, d2, a1, b1, c1, d1, timeinseconds1, timeinseconds2, threshold1, threshold2, vo2maxperkgperminute = setimprovfrnewtimes(matchparts)
    return a2, b2, c2, d2, a1, b1, c1, d1, timeinseconds1, timeinseconds2, threshold1, threshold2, vo2maxperkgperminute, swimmername

def save_swimmer(pldistmetric, sex, bodyweightkg, timeinseconds1, timeinseconds2, threshold1, threshold2, vo2maxperkgperminute, swimmername, a2 = 0, b2 = 0, c2 = 0, d2 = 0, a1 = 0, b1 = 0, c1 = 0, d1 = 0):
    pldistmetric, sex, vo2maxperkgperminute, bodyweightkg, swimmername = startinfo()
    a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3 = speedfit()
    swimmername = {
    'pldistmetric': pldistmetric,
    'sex': sex,
    'vo2maxperkgperminute': vo2maxperkgperminute,
    'bodyweightkg': bodyweightkg,
    'regressionvars': [a2, b2, c2, d2, a1, b1, c1, d1, a3, b3, c3],
    'timeinseconds1': timeinseconds1,
    'timeinseconds2': timeinseconds2,
    'threshold1': threshold1,
    'threshold2': threshold2
    }
    with open("swimmers.json", 'w', encoding="utf-8") as f:    
        json.dump(swimmername, f, indent=4, sort_keys=True)

    return swimmername

# print(timeinseconds2)
# print(threshold1)
# print(threshold2)

# EXAMPLE: Mlvl(optthreshset(0),anglyc,0.2,0.4

#move non indEnted stuff calling func to in another func where needed










