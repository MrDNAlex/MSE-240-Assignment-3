# Alexandre Dufresne-Nappert
# Assignment 3
# Nov 26 2025
# File with functions to create smaller datasets

# Imports
import pandas
from constants import *

def compute_correct_dataset_experiment_2(dataframe: pandas.DataFrame):
    """compute_correct_dataset_experiment_2
    
    A function for computing the final correct data set with the sum of streams by an artist, this can be used to verify if the Top K solution is correct
    
    Parameters:
        dataframe (pandas.DataFrame) - Full Dateset DataFrame with all the top charts from Spotify
    """
    
    reduced_charts = pandas.DataFrame(columns=dataframe.columns)
    
    for i in range(len(dataframe)):
        
        if i % 10000 == 0:
            print(f"{float(i)/float(len(dataframe))*100}% Complete")
        
        song_name = dataframe.loc[i, "name"]
        song_streams = dataframe.loc[i, "streams"]
        
        mask = reduced_charts["name"] == song_name
        
        if not mask.any():
            reduced_charts.loc[len(reduced_charts)] = dataframe.loc[i]
        else:
            index = reduced_charts[mask].index[0]
            current_streams = reduced_charts.loc[index, "streams"]
            
            if song_streams > current_streams:
                reduced_charts.loc[index, "streams"] += song_streams
                
    reduced_charts.to_csv("./data/final_charts.csv")

def generate_larger_datasets_experiment_3():
    """generate_larger_datasets_experiment_3
    
    Computes larger random datasets to evaluate further trends
    """
    ns = [10000, 20000, 30000, 40000, 50000, 100000, 200000, 300000, 400000, 500000]
    
    filename = "data/charts.csv"
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    for n in ns:
        newDataSet = dataframe.sample(n=n, random_state=DEFAULT_RANDOM_SEED)
        
        newDataSet.to_csv(f"./data/charts{n}.csv")
    