import argparse
import glob
import pandas as pd

RANK = 0
QUOTA = 1
CATEGORY = 13
ROUND_1 = (2,3)
ROUND_2 = (6,7)
ROUND_3 = (10,11)

TARGET_QUOTAS = ["AI", "AD", "-"]
TARGET_CATEGORIES = ["General", "-"]

def filter_df(df):
    df = df[df[QUOTA].isin(TARGET_QUOTAS)]
    df = df[df[CATEGORY].isin(TARGET_CATEGORIES)]
    return df

def create_data_json(data_dir):
    #csvs_path = f"{data_dir}/table_2.csv"
    csvs_path = f"{data_dir}/table_*.csv"
    files = glob.glob(csvs_path)

    filtered_dfs = []
    for f in files:
        df = filter_df(pd.read_csv(f, header=None))
        filtered_dfs.append(df)

    df = pd.concat(filtered_dfs, ignore_index=True)

    sorted_df = df.sort_values(by=RANK)
    print(sorted_df)
    
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir")
    args = parser.parse_args()

    create_data_json(args.data_dir)
