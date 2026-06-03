

bcf = "/data/CRGGH/gouveiamh/AoU/Phased_chr*.bcf"
baseFolder = "/data/CRGGH/gouveiamh/Aou/KFold/"

gm = "/data/CRGGH/gouveiamh/AoU/genetic_map/chr*.b38.gmap.gz"
lines = open(f"Line.txt", "w")

for dataset in ["OneThousand", "Harmonized"]:
    for chrom in range(1,23):
        for fold in range(1, 11):
            lines.write(f"python runTest.py -B {bcf.replace('*', str(chrom))} -c {chrom} -g {gm.replace('*', str(chrom))} -T {baseFolder}/TrainTest/{dataset}_Test{fold}_Train "
                  f"-t {baseFolder}/TrainTest/{dataset}_Test{fold}_Test -n 60 -O /data/CRGGH/gouveiamh/AoU/KFold/{dataset}_K{fold} -o {dataset}_{chrom} --bcftools bcftools "
                  f"--gnomix gnomix.py -b /data/CRGGH/gouveiamh/AoU/arrays.bim\n")