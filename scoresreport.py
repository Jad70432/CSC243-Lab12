try:
    with open("scores.txt","r") as file:
        records=[]
        count=0
        for line in file:
            fields=line.strip().split(",")
            name=fields[0].strip()
            score=fields[1].strip()
            try:
                score=int(score)
                records.append([name,score])
                count=count+1

                if name=="Karim":
                    print(score)
            except ValueError:
                continue
        print(count)

        with open("scores.txt","w") as file:
            for record in records:
                name=record[0]
                score=record[1]
                if name=="Maya":
                    score=88
                    file.write(name+","+str(score)+"\n")
                elif name!="Nour":
                    file.write(name+","+str(score)+"\n")
        with open("pass.txt","w") as file:
            for record in records:
                name=record[0]
                score=record[1]
                if name=="Maya":
                    score=88
                if name!="Nour" and score>=60:
                    file.write(name+"\n")

except FileNotFoundError:
    print("File not found.")