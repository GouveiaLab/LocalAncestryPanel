ancList = ["AFR", "AMR", "EAS", "EUR", "SAS"]

dictSamples = {}

fileOut = open("Reference1000G.txt", "w")
for anc in ancList:
    fileIn = open(f"./DanList/{anc}.txt", "r")

    ancPrint = anc
    if anc == "AMR":
        ancPrint = "NAT"

    for line in fileIn:
        if line.strip() not in dictSamples:
            fileOut.write(line.strip() + "\t" + anc + "\n")
            dictSamples[line.strip()] = ancPrint
        else:
            print(f"{line.strip()} is duplicated. Previously was reported with {dictSamples[line.strip()]} anc")
fileOut.close()