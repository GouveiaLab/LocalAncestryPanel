fileIn = open("igsr_samples.tsv")
fileOut = open("ReferenceRaw.txt", "w")

header = True
for line in fileIn:
    if header:
        header = False
    else:
        split = line.strip().split("\t")
        ID = split[0]
        ancID = split[5]
        if "," not in ancID:
            fileOut.write(f"{ID}\t{ancID}\n")
fileOut.close()
fileIn.close()

