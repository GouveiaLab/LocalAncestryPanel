#!/usr/bin/env python3

import argparse
import pandas as pd
from sklearn.model_selection import StratifiedKFold

def readCorrespondence(input_file):
    df = pd.read_csv(input_file, sep = "\t", dtype=str,  names=["IID", "Pop"])

    #print(df.head())

    before = len(df)
    df = df.drop_duplicates(subset="IID")

    df.columns = df.columns.str.strip()
    df = df[["IID", "Pop"]].dropna()

    removed = before - len(df)
    if removed > 0:
        print(f"  Removed {removed} duplicate IID(s)/NA.")
    return df



def writeFold(df, index, filepath):
    subset = df.iloc[index][["IID", "Pop"]]
    subset.to_csv(filepath, sep="\t", index=False, header=False)
    return len(subset)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="K-Fold Local Ancestry Panel Test")
    parser.add_argument("-c" ,"--correspondence", required=True,
        help="Input file with IID and Pop columns (tab or space separated)")
    parser.add_argument("-k", "--numFolds", type=int, required=True,
        help="Number of folds", default = 10)
    parser.add_argument("-o", "--outPrefix", required=True,
        help="Output file prefix")

    args = parser.parse_args()

    print(f"Loading data from: {args.correspondence}")
    df = readCorrespondence(args.correspondence)

    #Summary information
    n_samples = len(df)
    ancestries = df["Pop"].unique()
    print(f"  Samples    : {n_samples}")
    print(f"  Ancestries : {len(ancestries)} -> {sorted(ancestries)}")
    for pop in sorted(ancestries):
        print(f"\t  {pop}: {len(df[df['Pop'] == pop])}")
    print(f"  K          : {args.numFolds}")
    print(f"  Prefix     : {args.outPrefix}")
    print()

    #Split using Sklearn:

    skf = StratifiedKFold(n_splits=args.numFolds, shuffle=True, random_state=42)
    for index, (trainIndex, testIndex) in enumerate(skf.split(df["IID"], df["Pop"]), start=1):
        trainFile = f"{args.outPrefix}_Test{index}_Train"
        testFile  = f"{args.outPrefix}_Test{index}_Test"

        nTrain = writeFold(df, trainIndex, trainFile)
        nTest  = writeFold(df, testIndex,  testFile)

        # Verify all ancestries present in both splits
        trainPops = set(df.iloc[trainIndex]["Pop"].unique())
        testPops  = set(df.iloc[testIndex]["Pop"].unique())
        missingTrain = set(ancestries) - trainPops
        missingTest  = set(ancestries) - testPops

        status = "OK"
        if missingTrain or missingTest:
            status = f"WARNING - missing in train: {missingTrain or 'none'}, test: {missingTest or 'none'}"

        print(f"Fold {index:>{len(str(args.numFolds))}}: "
              f"train={nTrain:>5} samples -> {trainFile}")
        print(f"{'':>{len(str(args.numFolds))+6}} "
              f"test ={nTest:>5} samples -> {testFile}")
        print(f"{'':>{len(str(args.numFolds))+6}} Ancestries check: {status}")
        print()

    print("Done.")



