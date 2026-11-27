def main():
    records = []

    try:
        with open("scores.txt", "r") as file:
            for line in file:
                fields = line.strip().split(",")
                name = fields[0]

                try:
                    score = int(fields[1])
                except ValueError:
                    continue

                records.append([name, score])

                if name == "Karim":
                    print(score)

    except FileNotFoundError:
        print("File not found.")
        return

    print(len(records))
    
    
    updated = []

    for record in records:
        if record[0] == "Maya":
            record[1] = 88

        if record[0] != "Nour":
            updated.append(record)

    with open("scores.txt", "w") as file:
        for record in updated:
            file.write(record[0] + "," + str(record[1]) + "\n")

    with open("pass.txt", "w") as file:
        for record in updated:
            if record[1] >= 60:
                file.write(record[0] + "\n")
if __name__=="__main__":
    main()
