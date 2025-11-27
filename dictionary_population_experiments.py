# Alexandre Dufresne-Nappert
# Assignment 3
# Nov 26 2025
# File Containing Dictonary Population Experiments and Helper Functions

# Imports
from plotting import *
from constants import *
from dictionary_manipulation import *

###############
# CORE LOGIC  #
###############

def populate_experiment_1(dataframe : pandas.DataFrame, strategy: str, average: int, experiment_name: str, num_data_points: int = 100):
    """populate_experiment_1

    Runs multiple experiments of populating a dictionary data type and saves it's data over numerous data points. Averages the results and saves it into a CSV File. 
    Designed to be generic so that it can be run with multiple different settings in series 

    Parameters:
        dataframe (pandas.DataFrame) - The dataframe with the top charts data
        strategy (str) - Name of the strategy/dictionary type to use
        average (int) - Number of runs to average the result over
        num_data_points (int) - The Number of Data points to collect for a single run
    """
    
    # Initialize initial info
    total_results = []
    paths = []
    num_of_steps = len(dataframe) // num_data_points
    
    for avg in range(average):
        results = []
        
        # Loop through all the data point indexes
        for n in range(num_of_steps, len(dataframe) + 1, num_of_steps):
            
            # Sample the Data 
            sampled_data = dataframe.sample(n=n, random_state=DEFAULT_RANDOM_SEED+avg*n)
            
            # Initialize, populate and append data
            dictionary = initialize_dictionary(strategy)
            pop_results = populate_dictionary(sampled_data, dictionary)
            pop_results['n'] = n
            pop_results['strategy'] = strategy
            
            results.append(pop_results)
        
        # Save the runs data and append to total results
        paths.append(save_results_to_csv(results, f"populate-run{avg}", f"populate-{strategy}", experiment_name))
        total_results.append(results)
    
    # Save the Averaged Data
    avg_results = average_results(total_results)
    paths.append(save_results_to_csv(avg_results, f"populate-avg", f"populate-{strategy}", experiment_name))
    return paths

#########################
# EXPERIMENT FUNCTIONS  #
#########################

def run_experiment_1(gen_data : bool):
    """run_experiement_1

    Generates the Dictionary Population Data and Plots it for the charts5000.csv set with an everaging of 10

    Paremeters:
        dataframe (pandas.DataFrame): Pandas Dataframe with the Top Charts Data
        average (int): Number of Runs to Average over
        gen_data (bool): Boolean determining whether data should be generated
    """
    
    filename = "data/charts5000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    average = 10
    experiment_name = "Experiment1"
    strategies = [UNSORTED_TABLE_MAP, SORTED_TABLE_MAP, BINARY_SEARCH_TREE, AVL_TREE, CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT]
    
    # Generate the Data if necessary
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = populate_experiment_1(dataframe, strat, average, experiment_name, 100)

        path_dataframe.to_csv(f"./results/{experiment_name}/populate-experiment-1-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{experiment_name}/populate-experiment-1-paths.csv")
    
    # Plot every Strategy
    for col in path_dataframe.columns:
        plot_single_strategy(path_dataframe[col])
        
    plot_strategy_comparison([UNSORTED_TABLE_MAP, SORTED_TABLE_MAP], path_dataframe, f"{UNSORTED_TABLE_MAP} and {SORTED_TABLE_MAP}", experiment_name)
    plot_strategy_comparison([BINARY_SEARCH_TREE, AVL_TREE], path_dataframe,  f"{BINARY_SEARCH_TREE} and {AVL_TREE}", experiment_name)
    plot_strategy_comparison([CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT], path_dataframe, f"{CHAIN_HASHMAP} and {PROBE_HASHMAP} and {BUILT_IN_DICT}", experiment_name)
    
    # Plot Full Comparison
    plot_strategy_comparison(strategies, path_dataframe, "All", experiment_name)

def run_experiment_2(gen_data : bool):
    """run_experiement_2

    Generates the Dictionary Population Data and Plots it for the charts20000.csv set with an averaging of 5

    Paremeters:
        gen_data (bool): Boolean determining whether data should be generated
    """
    
    filename = "data/charts20000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    average = 5
    experiment_name = "Experiment2"
    strategies = [UNSORTED_TABLE_MAP, SORTED_TABLE_MAP, BINARY_SEARCH_TREE, AVL_TREE, CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT]
    
    # Generate the Data if necessary
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = populate_experiment_1(dataframe, strat, average, experiment_name, 100)

        path_dataframe.to_csv(f"./results/{experiment_name}/populate-experiment-2-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{experiment_name}/populate-experiment-2-paths.csv")
    
    # Plot every Strategy
    for col in path_dataframe.columns:
        plot_single_strategy(path_dataframe[col])
        
    plot_strategy_comparison([UNSORTED_TABLE_MAP, SORTED_TABLE_MAP], path_dataframe, f"{UNSORTED_TABLE_MAP} and {SORTED_TABLE_MAP}", experiment_name)
    plot_strategy_comparison([BINARY_SEARCH_TREE, AVL_TREE], path_dataframe,  f"{BINARY_SEARCH_TREE} and {AVL_TREE}", experiment_name)
    plot_strategy_comparison([CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT], path_dataframe, f"{CHAIN_HASHMAP} and {PROBE_HASHMAP} and {BUILT_IN_DICT}", experiment_name)
    
    # Plot Full Comparison
    plot_strategy_comparison(strategies, path_dataframe, "All", experiment_name)
    
def run_experiment_3(gen_data : bool):
    """run_experiement_3

    Generates the Dictionary Population Data and Plots it for the charts50000.csv set with an averaging of 5

    Paremeters:
        gen_data (bool): Boolean determining whether data should be generated
    """
    
    filename = "data/charts50000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    average = 5
    experiment_name = "Experiment3"
    strategies = [SORTED_TABLE_MAP, BINARY_SEARCH_TREE, AVL_TREE, CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT]
    
    # Generate the Data if necessary
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = populate_experiment_1(dataframe, strat, average, experiment_name, 100)

        path_dataframe.to_csv(f"./results/{experiment_name}/populate-experiment-3-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{experiment_name}/populate-experiment-3-paths.csv")
    
    # Plot every Strategy
    for col in path_dataframe.columns:
        plot_single_strategy(path_dataframe[col])
    
    plot_strategy_comparison([BINARY_SEARCH_TREE, AVL_TREE], path_dataframe,  f"{BINARY_SEARCH_TREE} and {AVL_TREE}", experiment_name)
    plot_strategy_comparison([CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT], path_dataframe, f"{CHAIN_HASHMAP} and {PROBE_HASHMAP} and {BUILT_IN_DICT}", experiment_name)
    
    # Plot Full Comparison
    plot_strategy_comparison(strategies, path_dataframe, "All", experiment_name)

def run_experiment_4(gen_data : bool):
    """run_experiement_4

    Generates the Dictionary Population Data and Plots for the fastest Datastructures for the charts.csv (Full Dataset) set with an averaging of 2

    Paremeters:
        gen_data (bool): Boolean determining whether data should be generated
    """
    
    filename = "data/charts.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    average = 1
    experiment_name = "Experiment4"
    strategies = [SORTED_TABLE_MAP, CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT]
    
    # Generate the Data if necessary
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = populate_experiment_1(dataframe, strat, average, experiment_name, 10)

        path_dataframe.to_csv(f"./results/{experiment_name}/populate-experiment-4-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{experiment_name}/populate-experiment-4-paths.csv")
    
    # Plot every Strategy
    for col in path_dataframe.columns:
        plot_single_strategy(path_dataframe[col])
    
    plot_strategy_comparison([BINARY_SEARCH_TREE, AVL_TREE], path_dataframe,  f"{BINARY_SEARCH_TREE} and {AVL_TREE}", experiment_name)
    plot_strategy_comparison([CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT], path_dataframe, f"{CHAIN_HASHMAP} and {PROBE_HASHMAP} and {BUILT_IN_DICT}", experiment_name)
    
    # Plot Full Comparison
    plot_strategy_comparison(strategies, path_dataframe, "All", experiment_name)

def run_experiment_5(gen_data: bool):
    """run_experiement_4

    Creates a Histogram of the Average times to populate a Dictionary based on it's chosen startegy using the full Dataset

    Paremeters:
        gen_data (bool): Boolean determining whether data should be generated
    """
    
    filename = "data/charts.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    average = 5
    experiment_name = "Experiment5"
    strategies = [SORTED_TABLE_MAP, PROBE_HASHMAP, BUILT_IN_DICT]

    if gen_data:
        path_dataframe = pandas.DataFrame()
        
        for strat in strategies:
            results = []
            
            for _ in range(average):
                # Initialize, populate and append data
                dictionary = initialize_dictionary(strat)
                pop_results = populate_dictionary(dataframe, dictionary)
                pop_results['n'] = len(dataframe)
                pop_results['strategy'] = strat
                
                results.append(pop_results)
                print("Finished")
                
            path_dataframe[strat] = [save_results_to_csv(results, f"populate-run", f"populate-{strat}", experiment_name)]
        
        path_dataframe.to_csv(f"./results/{experiment_name}/populate-experiment-5-paths.csv", index=False)

    path_dataframe = pandas.read_csv(f"./results/{experiment_name}/populate-experiment-5-paths.csv")

    avg_times = {} 

    for strat in strategies:
        strat_times = []

        for path in path_dataframe[strat]:
            df = pandas.read_csv(path)
            strat_times.append(df["total_time"].iloc[0])

        avg_times[strat] = strat_times

    # Build histogram data
    all_means = [pandas.Series(times).mean() for times in avg_times.values()]
    labels = strategies

    plt.figure(figsize=(16, 10))
    plt.bar(labels, all_means)
    plt.xlabel("Dictionary Strategy")
    plt.ylabel("Average Populate Time (s)")
    plt.title("Experiment 5 — Average total_time to Populate a Dictionary Per Strategy for Full Dataset")
    plt.tight_layout()
    plt.savefig(f"./results/{experiment_name}/populate-histogram.png")

def run_optimization_experiment_1(gen_data : bool):
    """run_optimization_experiment_1
    
    A function for benchmarking different optimizations of the Binary Search Tree Methods on the charts20000.csv Dataset
    """
    
    filename = "data/charts20000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    average = 5
    experiment_name = "OptimizationExperiment1"
    strategies = [BUILT_IN_DICT, BINARY_SEARCH_TREE, AVL_TREE, BINARY_SEARCH_TREE_OP1, AVL_TREE_OP1, AVL_TREE_OP2]
    
    # Generate the Data if necessary
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = populate_experiment_1(dataframe, strat, average, experiment_name, 100)

        path_dataframe.to_csv(f"./results/{experiment_name}/optimization-experiment-4-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{experiment_name}/optimization-experiment-4-paths.csv")
    
    # Plot Full Comparison
    plot_strategy_comparison(strategies, path_dataframe, "All", experiment_name)
