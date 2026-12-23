import json
from swim import inputo



def stand_shell(commands: dict):
    while True:
        inp = input("> ")

        filtered_input = inp.strip().lower()
        
        if filtered_input == "exit":
            break
        elif not filtered_input:
            pass
        elif filtered_input in commands:
            commands[filtered_input].__call__()
        else:
            print("Invalid command!")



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

def see_teams():
    for key in teams:
        print(key)
    wantteam = inputo(">")
    swimmers = teams[wantteam]

    def make_swimmer():
        swimmername = inputo("Name")
        pldistmetric = filter_input("Pool distance metric", ["lcm", "scy", "scm"]).upper()
        sex = filter_input("Sex", ["male", "female"]).upper()
        vo2maxperkgperminute = filter_input("VO2 max")
        bodyweightkg = filter_input("Weight")
        kgorlbs = filter_input("kg, or lbs", ["kilograms", "kg", "pounds", "lbs", "kilos"])
        if kgorlbs == "pounds" or "lbs":
            bodyweightkg = float(bodyweightkg)*0.45359237
        if pldistmetric == "scy":
            dists = [500, 1000]
        if pldistmetric == "lcm" or pldistmetric == "scm":
            dists = [400, 800]
        fiftytime = filter_input("50 time: ")
        onehundredtime = filter_input("100 time: ")
        twohundredtime = filter_input("200 time: ")
        fivehundredtime = filter_input("500 time: ")

        onethousandtime = filter_input("1000 time: ")
        fifteenhundredtime = filter_input("1500 time: ")
        twothousandtime = filter_input("2000 time: ")
        fivethousandtime = filter_input("5000 time: ")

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
    def see_swimmersvals():
        for key in wantteam:
            print(key)
        wantswimmer = inputo(">", [wantteam])
        for i in wantswimmer:
            print(i)
        def edit_swimmersvals():
            def edit_name():
                pass
            def edit_pldistmetric():
                pass
            def edit_sex():
                pass
            def edit_vo2max():
                pass
            def edit_weight():
                pass
            def edit_times():
                pass



            SCOMMANDS = {
                    "edit_name": edit_name,
                    "edit_metric": edit_pldistmetric,
                    "edit_sex": edit_sex,
                    "edit_vo2max": edit_vo2max,
                    "edit_weight": edit_weight,
                    "edit_times": edit_times,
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
        "make_sw": make_swimmer,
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
