# Your name
# Which assignment/problem this is
# The date that the code was written
# A description of what the program does

# data processing imports
import pandas
import ast
import matplotlib.pyplot as plt

# experiment imports
import time
import os

# map imports
from datastructures.map.unsorted_table_map import UnsortedTableMap
from datastructures.map.sorted_table_map import SortedTableMap
from datastructures.map.chain_hash_map import ChainHashMap
from datastructures.map.probe_hash_map import ProbeHashMap

# priority queue imports
from datastructures.priority_queue.unsorted_priority_queue import UnsortedPriorityQueue

# Search Tree Imports
from datastructures.search_tree.binary_search_tree import TreeMap
from datastructures.search_tree.avl_tree import AVLTreeMap 

# Priority Queue Imports
from datastructures.priority_queue.sorted_priority_queue import SortedPriorityQueue
from datastructures.priority_queue.heap_priority_queue import HeapPriorityQueue
from datastructures.priority_queue.adaptable_heap_priority_queue import AdaptableHeapPriorityQueue

# Optimization Imports
from datastructures.search_tree.binary_search_tree_op1 import TreeMapOp1
from datastructures.search_tree.avl_tree_op1 import AVLTreeMapOp1 
from datastructures.search_tree.avl_tree_op2 import AVLTreeMapOp2


# CONSTANTS
DEFAULT_RANDOM_SEED = 20251128

UNSORTED_TABLE_MAP = "unsorted_table_map"
SORTED_TABLE_MAP = "sorted_table_map"
BINARY_SEARCH_TREE = "bst"
AVL_TREE = "avl_tree"
CHAIN_HASHMAP = "chain_hashmap"
PROBE_HASHMAP = "probe_hashmap"
BUILT_IN_DICT = "builtin_dict"


BINARY_SEARCH_TREE_OP1 = "bst_op1"
AVL_TREE_OP1 = "avl_tree_op1"
AVL_TREE_OP2 = "avl_tree_op2"

BRUTE_FORCE = "brute_force"
UNSORTED_PRIORITY_QUEUE = "unsorted_priority_queue"
SORTED_PRIORITY_QUEUE = 'sorted_priority_queue'
HEAP_PRIORITY_QUEUE = 'heap_priority_queue'
ADAPTABLE_PRIORITY_QUEUE = 'adaptable_priority_queue'

###############
# CORE LOGIC  #
###############

def initialize_dictionary(strategy : str):
    """Initializes an empty dictionary/map object"""
    if strategy == UNSORTED_TABLE_MAP:
        return UnsortedTableMap()
    elif strategy == SORTED_TABLE_MAP:
        return SortedTableMap()
    elif strategy == BINARY_SEARCH_TREE:
        return TreeMap()
    elif strategy == AVL_TREE:
        return AVLTreeMap()
    elif strategy == CHAIN_HASHMAP:
        return ChainHashMap()
    elif strategy == PROBE_HASHMAP:
        return ProbeHashMap()
    elif strategy == BUILT_IN_DICT:
        return {}
    elif strategy == AVL_TREE_OP1:
        return AVLTreeMapOp1()
    elif strategy == AVL_TREE_OP2:
        return AVLTreeMapOp2()
    elif strategy == BINARY_SEARCH_TREE_OP1:
        return TreeMapOp1()
    
    # unexpected value
    raise ValueError(f"Unrecognized dictionary strategy '{strategy}'.")


def populate_dictionary(dataframe, dictionary) -> dict:
    """ populate_dictionary
        Populates a dictionary (aka map) object from data in a dataframe

        dataframe:  a pandas DataFrame object representing Spotify data
        dictionary: an initialized, empty dictionary/map object

        returns a dictionary with timing data
    """
    # setup timing data dictionary
    time_stats = {}
    time_stats['total_time'] = 0.0
    time_stats['lookup_time_total_ns'] = 0.0
    time_stats['lookup_n'] = 0
    time_stats['add_time_total_ns'] = 0.0
    time_stats['add_n'] = 0
    
    # start timer for overall time
    total_time_start_s = time.process_time()
    for artist_list_str in dataframe['artists']: # for each record
        artist_list = ast.literal_eval(artist_list_str) # evaluate literal from string
        for artist in artist_list: # for each artist in the artist list

            #first lookup: check if an artist is in the data structure
            lookup_start_time = time.process_time_ns()
            artist_in_dictionary = (artist in dictionary)
            lookup_end_time = time.process_time_ns()
            time_stats['lookup_time_total_ns'] += lookup_end_time-lookup_start_time
            time_stats['lookup_n'] += 1

            # if object is in the dictionary
            if artist_in_dictionary:
                # second lookup to increment the play count
                lookup_start_time = time.process_time_ns()
                dictionary[artist] += 1
                lookup_end_time = time.process_time_ns()

                # update stats
                time_stats['lookup_time_total_ns'] += lookup_end_time-lookup_start_time
                time_stats['lookup_n'] += 1
            else:
                # not in the dictionary, need to add the artist
                add_start_time = time.process_time_ns()
                dictionary[artist] = 1
                add_end_time = time.process_time_ns()

                #update stats
                time_stats['add_time_total_ns'] += add_end_time-add_start_time
                time_stats['add_n'] += 1
    total_time_end_s = time.process_time()

    # calculate averages and total time
    time_stats['total_time'] = total_time_end_s - total_time_start_s
    time_stats['lookup_time_avg_ns'] = time_stats['lookup_time_total_ns']/time_stats['lookup_n']
    time_stats['add_time_avg_ns'] = time_stats['add_time_total_ns']/time_stats['add_n']
    return time_stats

def populate_dictionary_streams(dataframe, dictionary) -> dict:
    
    for i in range(len(dataframe["artists"])):
        artist_list = ast.literal_eval(dataframe["artists"][i])
        for artist in artist_list:
            artist_in_dictionary = (artist in dictionary)
            
            if artist_in_dictionary:
                dictionary[artist] += dataframe["streams"][i]
            else:
                dictionary[artist] = dataframe["streams"][i]

def find_top_k(dictionary, strategy, k=20, print_output=True) -> dict:
    """ find_top_k
        Finds the top k Spotify artists from a populated dictionary/map object

        dictionary: a populated dictionary/map object
        k: the number of top artists to find (default 20)
        print_output: boolean value indicating whether output should be printed (default True)

        returns a dictionary with timing data
    """

    # setup timing data dictionary
    time_stats = {}
    time_stats['n'] = len(dictionary)
    time_stats['strategy'] = strategy
    time_stats['k'] = k
    time_stats['total_time_s'] = 0.0
    time_stats['operation_time_total_ns'] = 0.0
    
    # start timer for overall time
    start_time_s = time.process_time()
    if strategy == BRUTE_FORCE:
        
        # Initialize a new Dictionary to Store the top Artists
        top_k = initialize_dictionary(BUILT_IN_DICT)
        
        for i in range(k):
            top_artist = ""
            top_streams = 0
            for artist in dictionary.keys():
                streams = dictionary[artist]
                if streams > top_streams:
                    top_artist = artist
                    top_streams = streams
                    
            top_k[top_artist] = top_streams
            
    elif strategy == UNSORTED_PRIORITY_QUEUE:
        pq = UnsortedPriorityQueue()
        # use pq.add() to populate pq
        
        # use pq.remove_min() and pq.min() to find the top k
        
        if print_output:
                raise NotImplementedError(f"Printing not implemented.")
                # TODO implement something like this:
                # print(f"{artist_name} has {play_amout} plays.")
        # do something like this to update timing information:
        # time_stats['operation_time_avg_ns'] = time_stats['operation_time_total_ns']/time_stats['n']
    else:
        raise ValueError(f"Unrecognized top k strategy '{strategy}'.")
    
    end_time_s = time.process_time()
    
    # calculate total time
    time_stats['total_time_s'] = end_time_s - start_time_s
    
    return time_stats




#########################
# EXPERIMENT FUNCTIONS  #
#########################



def save_results_to_csv(results : list[dict], prefix : str, dir: str):
    """ save_results
        saves the results of an experiment to ./results/

        results: a list a dictionaries representing each row in the results
        prefix: a string for the file prefix
    """
    if not os.path.exists(f"./results/"):
        os.mkdir(f"./results/")
    
    if not os.path.exists(f"./results/{dir}/"):
        os.mkdir(f"./results/{dir}/")
        
    path = f"results/{dir}/{prefix.strip()}-{time.strftime('%Y-%m-%d-%H-%M-%S')}.csv"
    
    topk_results_df = pandas.DataFrame(results)
    topk_results_df.to_csv(path, index=False)
    
    return path
    
def dictionary_experiment_1(dataframe, print_output=True):
    """Example function that compares dictionary/map data structures
        dataframe: a pandas dataframe containing the full data set
        print_output: boolean value indicating whether output of current status should be printed (default True)
    """

    # setup experiment variables
    results = []
    experiment_step = len(dataframe)//20

    for n in range(experiment_step, len(dataframe), experiment_step):
        # setup data
        dataframe_sampled = dataframe.sample(n=n,random_state=DEFAULT_RANDOM_SEED) # sample the dataframe to be size n
        for strategy in ["unsorted_table_map", "sorted_table_map"]:
            dictionary = initialize_dictionary(strategy)
            # populate dictionary for given size and strategy
            result_populating = populate_dictionary(dataframe_sampled, dictionary)
            result_populating['n'] = n
            result_populating['strategy'] = strategy
            results.append(result_populating)
            
            if print_output:
                print(f"{strategy} (n={len(dataframe['artists'])}):")
                print(f"\tPopulating the dictionary took {result_populating['total_time']} seconds.")
                print(f"\t{result_populating['lookup_n']} lookups took an average of {result_populating['lookup_time_avg_ns']}ns")
                print(f"\t{result_populating['add_n']} adds took an average of {result_populating['add_time_avg_ns']}ns")
    save_results_to_csv(results, "dictionary", "experiment1")

def average_results(results: list[list[dict]]):
    """average_results
    
    Creates an average data set list from a list of multiple runs
    
    Parameters:
        results (list[list[dict]]) - List of the Lists of Dictionaries for an experiments results
    
    Returns:
        avg_results (list[dict]) - A List of Dictionary with the averaged results 
    """
    
    avg_results = []
    
    # Cache the Keys and the Length of each file
    keys = results[0][0].keys()
    count = len(results[0])
    avg_count = len(results)
    
    # Go through every row
    for i in range(count):
        avg_row = {}
    
        for key in keys:
                
            # Check if it isn't an Number type, if not, assign the value
            if not isinstance(results[0][0][key], (int, float)):
                avg_row[key] = results[0][0][key]
                continue
            
            # Initialize the Key if needed and Sum the Results
            if (not key in avg_row.keys()):
                avg_row[key] = 0

            # Go through every column and Key
            for j in range(len(results)):
                avg_row[key] += results[j][i][key]
            
            # Average the Results
            avg_row[key] /= avg_count
        
        avg_results.append(avg_row)
    
    return avg_results
        

def populate_experiment_1(dataframe : pandas.DataFrame, strategy: str, average: int, num_data_points: int = 100):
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
        paths.append(save_results_to_csv(results, f"populate-run{avg}", f"populate-{strategy}"))
        total_results.append(results)
    
    # Save the Averaged Data
    avg_results = average_results(total_results)
    paths.append(save_results_to_csv(avg_results, f"populate-avg", f"populate-{strategy}"))
    return paths

def plot_subplots(paths : list[str], colors: list, labels: list[str]):
    """plot_subplots
    
    Common function for plotting all subplots

    Args:
        paths (list[str]): list of file paths of Data to plot
        colors (list): List of colors for each of the plotted files
        labels (list[str]): List of labels for each of the plotted files
    """
    
    ns_to_ms = float(1)/float(1000000)
    fig, axes = plt.subplots(3, 2, figsize=(20, 20))
    
    # Plot all Data from the files generated 
    for i in range(len(paths)):
    
        dataframe = pandas.read_csv(paths[i])
        x_axis = dataframe['n']
    
        # Total Time
        axes[0, 0].plot(x_axis, dataframe['total_time'], color=colors[i], label=labels[i])
        axes[0, 0].set_xlabel("Number of Sampled Songs")
        axes[0, 0].set_ylabel("Total Time to Populate (seconds)")
        axes[0, 0].legend()
        
        # Lookup Time
        axes[1, 0].plot(x_axis, dataframe['lookup_time_total_ns']*ns_to_ms, color=colors[i], label=labels[i])
        axes[1, 0].set_xlabel("Number of Sampled Songs")
        axes[1, 0].set_ylabel("Total Lookup Time to Populate (ms)")
        axes[1, 0].legend()
        
        # Average Lookup Time
        axes[2, 0].plot(x_axis, dataframe['lookup_time_avg_ns']*ns_to_ms, color=colors[i], label=labels[i])
        axes[2, 0].set_xlabel("Number of Sampled Songs")
        axes[2, 0].set_ylabel("Average Lookup Time to Populate (ms)")
        axes[2, 0].legend()
        
        # Add Time
        axes[1, 1].plot(x_axis, dataframe['add_time_total_ns']*ns_to_ms, color=colors[i], label=labels[i])
        axes[1, 1].set_xlabel("Number of Sampled Songs")
        axes[1, 1].set_ylabel("Total Add Time to Populate (ms)")
        axes[1, 1].legend()
        
        # Average Add Time
        axes[2, 1].plot(x_axis, dataframe['add_time_avg_ns']*ns_to_ms, color=colors[i], label=labels[i])
        axes[2, 1].set_xlabel("Number of Sampled Songs")
        axes[2, 1].set_ylabel("Average Add Time to Populate (ms)")
        axes[2, 1].legend()
    

def plot_single_strategy(paths : list[str]):
    """plot_single_strategy
    
    Makes a Giant Plot with Subplots of all Data that can be compared Where all X Values are the Number of Sampled Songs and the Y Values are the Timings and Number of Lookups or Adding for Dictionary operations
    
    Parameters:
        paths (list[str]) - The list of file paths for the Strategy data to plot
    """

    common_path = os.path.dirname(paths[0])
    
    # Generate Labels
    labels = []
    for i in range(len(paths)):
        labels.append(f"run-{i+1}" if i < len(paths)-1 else "avg")
    
    # Get some pretty colours
    cmap = plt.get_cmap('magma')
    total = 2*(len(paths) - 1)
    colors = []
    for i in range(len(paths)-1):
        colors.append(cmap(i / total))
    
    # Append the Last colour for the Avg
    colors.append(cmap(0.99))
    
    # Plot the Data
    plot_subplots(paths, colors, labels)
    
    # Add Titles and Save Plot
    plt.suptitle(f"Plotted Dictionary Population Statistics for Strategy ({common_path.removeprefix("results/populate-")})")
    plt.tight_layout()
    plt.savefig(f"{common_path}/fig.png")
    plt.close()

def plot_strategy_comparison(strategies: list[str], path_dataframe: pandas.DataFrame, title_suffix: str):
    """plot_strategy_comparison

    Plots different types of Strategies to use for Comparison

    Args:
        strategies (list[str]): The Strategies that should be compared and plotted
        path_dataframe (pandas.DataFrame): The data frame containing the path to all the files to plot
        title_suffix (str): Additional suffix to add to the 
    """
    
    paths = []
    labels = []
    
    # Create the Paths and Labels Lists
    for strat in strategies:
        index = 0
        for path in path_dataframe[strat]:
            # check if the path contains "avg" inside it, skip if it doesn't include it
            if ("avg" not in path):
                continue
            paths.append(path)
            labels.append(f"{strat}-avg" if "avg" in path else f"{strat}-run-{index}")
            index += 1
    
    # Get some pretty colours
    cmap = plt.get_cmap('magma')
    total = (len(paths))
    colors = []
    for i in range(len(paths)):
        colors.append(cmap(i / total))
    
    # Plot the Data
    plot_subplots(paths, colors, labels)
    
    # Add Titles and Save Plots
    plt.suptitle(f"Comparison of the Averages of Similar typed Dictionary Population ({title_suffix})")
    plt.tight_layout()
    plt.savefig(f"./results/comparison-{title_suffix.replace(" and ", "-")}.png")
    plt.close()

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
    
    strategies = [UNSORTED_TABLE_MAP, SORTED_TABLE_MAP, BINARY_SEARCH_TREE, AVL_TREE, CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT]
    
    # Generate the Data if necessary
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = populate_experiment_1(dataframe, strat, average, 100)

        path_dataframe.to_csv("./results/populate-experiment-1-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv("./results/populate-experiment-1-paths.csv")
    
    # Plot every Strategy
    for col in path_dataframe.columns:
        plot_single_strategy(path_dataframe[col])
        
    plot_strategy_comparison([UNSORTED_TABLE_MAP, SORTED_TABLE_MAP], path_dataframe, f"{UNSORTED_TABLE_MAP} and {SORTED_TABLE_MAP}")
    plot_strategy_comparison([BINARY_SEARCH_TREE, AVL_TREE], path_dataframe,  f"{BINARY_SEARCH_TREE} and {AVL_TREE}")
    plot_strategy_comparison([CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT], path_dataframe, f"{CHAIN_HASHMAP} and {PROBE_HASHMAP} and {BUILT_IN_DICT}")
    
    # Plot Full Comparison
    plot_strategy_comparison(strategies, path_dataframe, "All")

def run_experiment_2(gen_data : bool):
    """run_experiement_2

    Generates the Dictionary Population Data and Plots it for the charts20000.csv set with an averaging of 5

    Paremeters:
        gen_data (bool): Boolean determining whether data should be generated
    """
    
    filename = "data/charts20000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    average = 5
    
    strategies = [UNSORTED_TABLE_MAP, SORTED_TABLE_MAP, BINARY_SEARCH_TREE, AVL_TREE, CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT]
    
    # Generate the Data if necessary
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = populate_experiment_1(dataframe, strat, average, 100)

        path_dataframe.to_csv("./results/populate-experiment-2-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv("./results/populate-experiment-2-paths.csv")
    
    # Plot every Strategy
    for col in path_dataframe.columns:
        plot_single_strategy(path_dataframe[col])
        
    plot_strategy_comparison([UNSORTED_TABLE_MAP, SORTED_TABLE_MAP], path_dataframe, f"{UNSORTED_TABLE_MAP} and {SORTED_TABLE_MAP}")
    plot_strategy_comparison([BINARY_SEARCH_TREE, AVL_TREE], path_dataframe,  f"{BINARY_SEARCH_TREE} and {AVL_TREE}")
    plot_strategy_comparison([CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT], path_dataframe, f"{CHAIN_HASHMAP} and {PROBE_HASHMAP} and {BUILT_IN_DICT}")
    
    # Plot Full Comparison
    plot_strategy_comparison(strategies, path_dataframe, "All")
    
def run_experiment_3(gen_data : bool):
    """run_experiement_3

    Generates the Dictionary Population Data and Plots it for the charts50000.csv set with an averaging of 5

    Paremeters:
        gen_data (bool): Boolean determining whether data should be generated
    """
    
    filename = "data/charts50000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    average = 5
    
    strategies = [SORTED_TABLE_MAP, BINARY_SEARCH_TREE, AVL_TREE, CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT]
    
    # Generate the Data if necessary
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = populate_experiment_1(dataframe, strat, average, 100)

        path_dataframe.to_csv("./results/populate-experiment-3-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv("./results/populate-experiment-3-paths.csv")
    
    # Plot every Strategy
    for col in path_dataframe.columns:
        plot_single_strategy(path_dataframe[col])
    
    plot_strategy_comparison([BINARY_SEARCH_TREE, AVL_TREE], path_dataframe,  f"{BINARY_SEARCH_TREE} and {AVL_TREE}")
    plot_strategy_comparison([CHAIN_HASHMAP, PROBE_HASHMAP, BUILT_IN_DICT], path_dataframe, f"{CHAIN_HASHMAP} and {PROBE_HASHMAP} and {BUILT_IN_DICT}")
    
    # Plot Full Comparison
    plot_strategy_comparison(strategies, path_dataframe, "All")

def run_optimization_experiment_1(gen_data : bool):
    """run_optimization_experiment_1
    
    A function for benchmarking different optimizations of the Binary Search Tree Methods
    """
    
    filename = "data/charts20000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    average = 5
    
    strategies = [BUILT_IN_DICT, BINARY_SEARCH_TREE, AVL_TREE, BINARY_SEARCH_TREE_OP1, AVL_TREE_OP1, AVL_TREE_OP2]
    
    # Generate the Data if necessary
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = populate_experiment_1(dataframe, strat, average, 100)

        path_dataframe.to_csv("./results/optimization-experiment-4-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv("./results/optimization-experiment-4-paths.csv")
    
    # Plot Full Comparison
    plot_strategy_comparison(strategies, path_dataframe, "All")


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
    
def topk_experiment_1(dataframe, dictionary_strategy, print_output=True):
    """Example function that compares finding the top k Spotify artists
        dataframe: a pandas dataframe containing the full data set
        print_output: boolean value indicating whether output of current status should be printed (default True)
    """

    # setup experiment variables
    results_topk = [] #list to track results
    step_n = len(dataframe)//10 # step through 10 equal sizes of the data set

    # loop through dataset sizes
    for n in range(step_n, len(dataframe), step_n):
        # setup data
        dataframe_sampled = dataframe.sample(n=n,random_state=DEFAULT_RANDOM_SEED) # sample the dataframe to be size n
        dictionary = initialize_dictionary(dictionary_strategy)
        populate_dictionary(dataframe_sampled, dictionary) # build the dictionary
        
        #loop through strategies
        for strategy in ["bruteforce", "priorityqueue"]:
            # loop through k values if relevant:
            for k in [20]:
                #run experiment
                if print_output:
                    print(f"Top-k strategy '{strategy}'\t(n={n} k={k})")
                time_stats = find_top_k(dictionary, strategy, k=k, print_output=False)
                results_topk.append(time_stats)
    # save output into a file
    save_results_to_csv(results_topk, "topk", "topk_experiment1")

def topk_experiment_custom_1(dataframe, dictionary_strategy, topk_strategy, num_data_points, average):
    dictionary = initialize_dictionary(dictionary_strategy)
    populate_dictionary_streams(dataframe, dictionary)
    
    top_k_stats = find_top_k(dictionary, BRUTE_FORCE, 20)




##################
# MAIN FUNCTION  #
##################
    
if __name__ == "__main__":

    GEN_DATA = True
    filename = "data/charts5000.csv" # small file for debugging
    #filename = "data/charts.csv" # full data set
    #filename = "data/charts20000.csv" # expanded data set
    
    dataframe = pandas.read_csv(filename, encoding="latin1")
    
    #compute_correct_dataset_experiment_2(dataframe)
    #generate_larger_datasets_experiment_3()

    #run_experiment_1(GEN_DATA)
    #run_experiment_2(GEN_DATA)
    #run_experiment_3(GEN_DATA)
    
    #run_optimization_experiment_1(GEN_DATA)

    #
    # find the top k 
    #

    # find the top k
    # find_top_k(dictionary, "bruteforce", k=20, print_output=True)
