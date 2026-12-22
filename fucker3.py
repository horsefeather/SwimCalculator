import json

with open("swimmers.json", 'rt') as f:
    data = json.load(f)


for k, v in data.items():
    print(v["weightKG"] * 4, end=" ")
    print(k, v)

with open("swimmers.json", 'wt') as f:
    json.dump(data, f, indent=4, sort_keys=True)

pass
