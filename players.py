s={}
t={}


def points_by_team(s,t):
    r={}
    for team in t:
        total=0
        for player in t[team]:
            total=total+s[player]
        r[team]=total
    return r
def main():
    with open("players.txt","r") as file:
        for line in file:
            if line.strip()=="":
                continue
            fields=line.strip().split()
            name=fields[0]
            points=int(fields[1])
            team=fields[2]
            s[name]=points
            if team not in t:
                t[team]=[]
            t[team].append(name)
    print("Scores:",s)
    print("Teams:",t)
    result=points_by_team(s,t)
    print("Points by team:",result)

main()