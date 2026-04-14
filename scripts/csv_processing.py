import os.path
from os import name

import pandas as pd

"""
Used to help: 
https://www.youtube.com/watch?v=NyS4l8RGFjk
https://www.geeksforgeeks.org
https://docs.python.org
https://pandas.pydata.org/docs
"""

def load_csv_group(group: str):
    combined_df = []

    os.chdir(f'/Users/nickbaret/PycharmProjects/OpenSpaceLeo/csv_data/{group}')
    for file in os.listdir(f'/Users/nickbaret/PycharmProjects/OpenSpaceLeo/csv_data/{group}'):
        #load in the csv into a df
        curr_df = pd.read_csv(file)
        #get the column drop list
        dlist = pop_column_drop_list(curr_df)
        #drop the columns
        dpd = curr_df.drop(columns=dlist)
        combined_df.append(dpd)
        print("Loaded:", file)

    print("all files in combined df list")

    concat_df = pd.concat(combined_df)
    return concat_df


def pop_column_drop_list(df):
  drop_list = []
  for col in df.columns:
    col_string = f'{col}'
    if col_string == 'ECCENTRICITY' or col_string == 'INCLINATION' or col_string == 'OBJECT_NAME':
        continue
    drop_list.append(col)
  return drop_list

def load_all_groups():
    groups = ['comms', 'misc','nav','scientific','special_interest','weather_earth_resource']
    group_dfs = []
    for group in groups:
        df = load_csv_group(group)
        df.drop_duplicates()
        group_dfs.append(df)
    return group_dfs

def convert_to_csv_files(list, groups):
    for i in range(len(list)):
        list[i].to_csv(f'/Users/nickbaret/PycharmProjects/OpenSpaceLeo/outputs/{groups[i]}.csv')
if __name__ == '__main__':
    #load the 5 groups
    df_list = load_all_groups()
    # groups = ['comms', 'misc', 'nav', 'scientific', 'special_interest', 'weather_earth_resource']
    # convert_to_csv_files(df_list, groups)
