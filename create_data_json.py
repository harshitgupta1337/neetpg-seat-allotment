import argparse
import glob
import pandas as pd

RANK = 0
QUOTA = 1
ALLOTTED_CATEGORY = 12
CANDIDATE_CATEGORY = 13
# (Institute, Course)
ROUND_1 = (2,3)
ROUND_2 = (6,7)
ROUND_3 = (10,11)

TARGET_QUOTAS = ["AI", "AD", "-"]

def filter_df(df):
    df = df[df[QUOTA].isin(TARGET_QUOTAS)]
    return df

def get_latest_round_val(row, inst_course):
    rounds = [ROUND_3, ROUND_2, ROUND_1]
    for r in rounds:
        idx = r[inst_course]
        if row[idx] != "-":
            return row[idx]

    assert False

def get_final_institute(row):
    return get_latest_round_val(row, 0)

def get_final_course(row):
    return get_latest_round_val(row, 1)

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

    sorted_df["final_institute"] = df.apply(get_final_institute, axis=1)
    sorted_df["final_course"] = df.apply(get_final_course, axis=1)
    sorted_df.rename(columns={RANK: "rank"}, inplace=True)
    sorted_df.rename(columns={ALLOTTED_CATEGORY: "allotted_category"}, inplace=True)

    sorted_df = sorted_df[["rank", "final_institute", "final_course", "allotted_category"]]
    # Save to JSON
    sorted_df.to_json("data.json", orient="records")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir")
    args = parser.parse_args()

    create_data_json(args.data_dir)
