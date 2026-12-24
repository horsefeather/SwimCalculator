import json
from swim import inputo







dvalues = {
    'pldistmetric': "SCY", #pldistmetric,
    'sex': "MALE", #sex,
    'vo2maxperkgperminute': 59, #vo2maxperkgperminute,
    'bodyweightkg': 52, #bodyweightkg,
    'timeinseconds1': [32, 66, 140, 340], #timeinseconds1,
    'timeinseconds2': [740, 1117, 1528, 3858], #timeinseconds2,
    'threshold1': 0.864, #threshold1,
    'threshold2': 0.9215 #threshold2
    }

dswimmers = {
    "D": dvalues
    }

teams = {
    "dteam": dswimmers
}

with open("teams.json", 'x') as f:
    json.dump(teams, f, indent=4, sort_keys=True)

with open("dteam.json", 'x') as f:
    json.dump(dswimmers, f, indent=4, sort_keys=True)

with open("dswimmers.json", 'x') as f:
    json.dump(dvalues, f, indent=4, sort_keys=True)

def lil_inp_loop(inp: any, mcommands: dict, tcommands: dict):
    if inp == "exit":
            return
    elif not inp:
        pass
    elif inp in mcommands:
        mcommands[inp.__call__()]
        return False
    elif inp in tcommands:
        tcommands[inp.__call__()]
        return False
    else:
        print("Invalid command!")

def filter_input(inputquestion: str, possmatches: list = None):
    if not possmatches:
        possmatches = []
    if possmatches and type(possmatches) is not list:
        possmatches = [possmatches]
    validChecker = lambda ci: ci in possmatches
    goodyet = False


    map = str.maketrans({",": " ", "[": "", "]": "", "'": ""})
    
    while not goodyet:

        theinput = inputo(inputquestion).strip().lower()
        theinput = str(theinput)
        theinput = theinput.translate(map)
        theinput = theinput.split()
        if len(theinput) == 1:
            theinput = str(theinput)
            theinput = theinput.translate(map)

        if possmatches != [] and validChecker(theinput):
            goodyet = True
        elif possmatches != [] and not validChecker(theinput):
            pass
        elif type(possmatches) != str:
            try:
                theinput = float(theinput)
                goodyet = True
            except (ValueError, TypeError):
                pass
    return theinput

def prg_save():
    print("Saving Data!")

def prg_help():
    print("Get bent buttnut!")

def command_list():
    pass


# Branching look like:
# teams = {team1: {swimmer1
#                 swimmer2
#                 swimmer3
#                 }
#         team2: {swimmer1
#                 swimmer2
#                 swimmer3
#                 }
#
#           }
# team1 = {
#           swimmer1: {
#                       'pldistmetric': "SCY", #pldistmetric,
                        #    'sex': "MALE", #sex,
                        #   'vo2maxperkgperminute': 59, #vo2maxperkgperminute,
                        #  'bodyweightkg': 52, #bodyweightkg,
                        # 'timeinseconds1': [32, 66, 140, 340], #timeinseconds1,
                            #'timeinseconds2': [740, 1117, 1528, 3858], #timeinseconds2,
                            #'threshold1': 0.864, #threshold1,
                            #'threshold2': 0.9215 #threshold2
                      #}
#       }
#
#


def see_teams():
    for key in teams:
        print(key)

    wantteam = inputo("> ")

    if wantteam == "exit":
        return
    elif not wantteam:
        pass
    elif wantteam in MCOMMANDS:
        MCOMMANDS[wantteam].__call__()
    else:
        print("Invalid command!")

    swimmers = teams[wantteam]
    
    def see_swimmersvals():
        for key in wantteam:
            print(key)

        wantswimmer = inputo("> ", [wantteam])

        if not lil_inp_loop(, MCOMMANDS, TCOMMANDS):
            return

        for i in wantswimmer:
            print(i)
        pldistmetric = wantswimmer['pldistmetric']
        sex = wantswimmer['sex']
        vo2maxperkgperminute = wantswimmer['vo2maxperkgperminute']
        bodyweightkg = wantswimmer['bodyweightkg']
        timeinseconds1 = wantswimmer['timeinseconds1']
        timeinseconds2 = wantswimmer['timeinseconds2']
        threshold1 = wantswimmer['threshold1']
        threshold2 = wantswimmer['threshold2']

        def make_swimmer(editbool = False, whichval = ''):
            if whichval == "name" or editbool == False:
                swimmername = inputo("Name")
            if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                return
            if whichval == "metric" or editbool == False:
                pldistmetric = filter_input("Pool distance metric", ["lcm", "scy", "scm"]).upper()
            if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                return
            if whichval == "sex" or editbool == False:
                sex = filter_input("Sex", ["male", "female"]).upper()
            if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                return
            if whichval == "vo2max" or editbool == False:
                vo2maxperkgperminute = filter_input("VO2 max")
            if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                return
            if whichval == "weight" or editbool == False:
                bodyweightkg = filter_input("Weight")
            if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                return
            if whichval == "units" or editbool == False:
                kgorlbs = filter_input("kg, or lbs", ["kilograms", "kg", "pounds", "lbs", "kilos"])
                if kgorlbs == "pounds" or "lbs":
                    bodyweightkg = float(bodyweightkg)*0.45359237
            if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                return

            
            if pldistmetric == "scy":
                dists = [500, 1000]
            if pldistmetric == "lcm" or pldistmetric == "scm":
                dists = [400, 800]


            if whichval == "times" or editbool == False:
                whichtime = filter_input("What time?", ["50time", "100time", "200time", "400time", "500time", "800time", "1000time", "1500time", "2000time", "5000time"])
                if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                    return
                if whichtime == "50time":
                    fiftytime = filter_input("50 time: ")
                    if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                        return
                if whichtime == "100time":
                    onehundredtime = filter_input("100 time: ")
                    if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                        return
                if whichtime == "200time":
                    twohundredtime = filter_input("200 time: ")
                    if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                        return
                if whichtime == "400time" or whichtime == "500time":
                    fivehundredtime = filter_input(f"{dists[0]} time: ")
                    if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                        return



                if whichtime == "800time" or whichtime == "1000time":
                    onethousandtime = filter_input(f"{dists[1]} time: ")
                    if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                        return
                if whichtime == "1500time":
                    fifteenhundredtime = filter_input("1500 time: ")
                    if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                        return
                if whichtime == "2000time":
                    twothousandtime = filter_input("2000 time: ")
                    if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                        return
                if whichtime == "5000time":
                    fivethousandtime = filter_input("5000 time: ")
                    if not lil_inp_loop(swimmername, MCOMMANDS, TCOMMANDS):
                                        return
    
                threshold2 = fiftytime/(fivehundredtime/10)
                threshold1 = fiftytime/(onethousandtime/20)
    
                timeinseconds1 = [fiftytime, onehundredtime, twohundredtime, fivehundredtime]
                timeinseconds2 = [onethousandtime, fifteenhundredtime, twothousandtime, fivethousandtime]
            
            s = {swimmername: {
                        pldistmetric: pldistmetric,
                        sex: sex,
                        vo2maxperkgperminute: vo2maxperkgperminute,
                        bodyweightkg: bodyweightkg,
                        timeinseconds1: timeinseconds1,
                        timeinseconds2: timeinseconds2,
                        threshold1: threshold1,
                        threshold2: threshold2
                    }}
            wantteam += s
            with open(f"{wantteam}.json", 'w') as f:
                json.dump(wantteam, f, indent=4, sort_keys=True)
        def edit_swimmer():
            whichswimmer = filter_input("Enter name of swimmer you want to edit: ", [wantswimmmer])
            if not lil_inp_loop(whichswimmer, MCOMMANDS, TCOMMANDS):
                return
            
            wantval = filter_input("> ", [wantswimmer])
            if not lil_inp_loop(wantval, MCOMMANDS, TCOMMANDS):
                return
            make_swimmer(True, wantval)


        SVCOMMANDS = {
            "make_s": make_swimmer,
            "edit_s": edit_swimmer

                    }

    def make_teams():
        team = inputo("Enter team name: ")

        teams += {
            team: [dswimmers]
            }
        with open("teams.json", 'w', encoding="utf-8") as f:
            json.dump(teams, f, indent=4, sort_keys=True)

        team += "swimmers"

        with open(f"{team}.json", 'x') as f:
            json.dump(dvalues, f, indent=4, sort_keys=True)


    TCOMMANDS = {
        "see_sw": see_swimmersvals,
        "make_t": make_teams
        
    }



def see_sets():
    pass

def exitbranch():
    pass

def try_set(team, swimmer, set):
    pass

def edit_teams(team, swimmer, set):
    pass

def edit_sets(team, swimmer, set):
    pass

def run_example():
    pass

MCOMMANDS = {
    "list-c": command_list,
    "save": prg_save,
    "help": prg_help,
    "see_t": see_teams,
    "edit_t": edit_teams,
    "see_s": see_sets,
    "exit": exitbranch,
    "try_s": try_set,
    "edit_s": edit_sets,
    "example": run_example
}

def main():
    while True:
        inp = input("> ")

        filtered_input = inp.strip().lower()
        
        if filtered_input == "exit":
            break
        elif not filtered_input:
            pass
        elif filtered_input in MCOMMANDS:
            MCOMMANDS[filtered_input].__call__.__call__()
        else:
            print("Invalid command!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print("Error Occured!")
        quit()

    print("\nThank you for using program!")
