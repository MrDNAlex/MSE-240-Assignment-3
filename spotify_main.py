# Your name
# Which assignment/problem this is
# The date that the code was written
# A description of what the program does

# data processing imports
import pandas

from plotting import *
from dataset_gen import *
from dictionary_manipulation import *
from datastructure_experiments import *

# experiment imports
import time

# priority queue imports
from datastructures.priority_queue.unsorted_priority_queue import UnsortedPriorityQueue
from datastructures.priority_queue.priority_queue_base import PriorityQueueBase

###############
# CORE LOGIC  #
###############

def create_topk_validation_set(dictionary, k):
    
    top_k = initialize_dictionary(BUILT_IN_DICT)
    
    # Use Brute Force Since it is Fast enough and has Guaranteed Answer
    for _ in range(k):
        top_artist = ""
        top_streams = -1
        for artist in dictionary.keys():
            streams = dictionary[artist]
            if streams >= top_streams:
                top_artist = artist
                top_streams = streams
                
        top_k[top_artist] = top_streams
        del dictionary[top_artist]
        
    return top_k

def is_valid_topk(valid_top_k: dict, priority_queue: dict):
    
    pq_topk = initialize_dictionary(BUILT_IN_DICT)
    
    for _ in range(len(priority_queue)):
        streams, artist = priority_queue.remove_min()
        pq_topk[artist] = streams
    
    return valid_top_k == pq_topk
    
def run_priority_queue(pq, dictionary, time_stats: dict, k: int):
    
    # Loop through all Artists
    for artist in dictionary.keys():
        # Cache the Streams
        streams = dictionary[artist]
        
        opp_start_time = time.process_time_ns()
        
        if len(pq) < k:
            pq.add(streams, artist)
        else:
            min_pair = pq.min()
            
            if streams >= min_pair[0]:
                pq.remove_min()
                pq.add(streams, artist)
            
        opp_end_time = time.process_time_ns()
        
        time_stats['operation_time_total_ns'] += opp_end_time - opp_start_time

def find_top_k(dictionary, strategy, valid_top_k: dict, k=20) -> dict:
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
        
        # Assume that Brute Force is always a Valid Set
        time_stats["valid_top_k"] = True
        
        # Initialize a new Dictionary to Store the top Artists
        top_k = initialize_dictionary(BUILT_IN_DICT)
        
        for i in range(k):
            opp_start_time = time.process_time_ns()
            top_artist = ""
            top_streams = -1
            for artist in dictionary.keys():
                streams = dictionary[artist]
                if streams >= top_streams:
                    top_artist = artist
                    top_streams = streams
                    
            top_k[top_artist] = top_streams
            del dictionary[top_artist]
            opp_end_time = time.process_time_ns()
            
            time_stats['operation_time_total_ns'] += opp_end_time - opp_start_time
            
    elif strategy == UNSORTED_PRIORITY_QUEUE:
        pq = UnsortedPriorityQueue()
        run_priority_queue(pq, dictionary, time_stats, k)
        
        time_stats["valid_top_k"] = is_valid_topk(valid_top_k, pq)
         
    elif strategy == SORTED_PRIORITY_QUEUE:
        pq = SortedPriorityQueue()
        run_priority_queue(pq, dictionary, time_stats, k)
        
        time_stats["valid_top_k"] = is_valid_topk(valid_top_k, pq)
            
    elif strategy == HEAP_PRIORITY_QUEUE:
        pq = HeapPriorityQueue()
        run_priority_queue(pq, dictionary, time_stats, k)
        
        time_stats["valid_top_k"] = is_valid_topk(valid_top_k, pq)
            
    elif strategy == ADAPTABLE_PRIORITY_QUEUE:
        pq = AdaptableHeapPriorityQueue()
        run_priority_queue(pq, dictionary, time_stats, k)
        
        time_stats["valid_top_k"] = is_valid_topk(valid_top_k, pq)

    else:
        raise ValueError(f"Unrecognized top k strategy '{strategy}'.")
    
    end_time_s = time.process_time()
    
    # calculate total time
    time_stats['total_time_s'] = end_time_s - start_time_s
    
    if not time_stats["valid_top_k"]:
        print(f"Invalid TopK Detected! {strategy} {k} {time_stats['n']}")
    
    return time_stats

#########################
# EXPERIMENT FUNCTIONS  #
#########################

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
                #time_stats = find_top_k(dictionary, strategy, k=k, print_output=False)
                #results_topk.append(time_stats)
    # save output into a file
    save_results_to_csv(results_topk, "topk", "topk_experiment1")

def topk_experiment_custom_1(dataframe, dictionary_strategy, topk_strategy, num_data_points, average, experiment_name: str, max_k: int = 101):
    
    paths = []
    num_of_steps = len(dataframe) // num_data_points

    for n in range(num_of_steps, len(dataframe) + 1, num_of_steps):
        total_results = []

        for avg in range(average):
            results = []
            
            # Sample the Data 
            sampled_data = dataframe.sample(n=n, random_state=DEFAULT_RANDOM_SEED+avg*n).reset_index(drop=True)
            
            dictionary = initialize_dictionary(dictionary_strategy)
            populate_dictionary_streams(sampled_data, dictionary)
            
            for k in range(5, max_k):
                valid_top_k = create_topk_validation_set(dictionary.copy(), k)
                
                top_k_stats = find_top_k(dictionary.copy(), topk_strategy, valid_top_k, k)
                top_k_stats["dict_strategy"] = dictionary_strategy
                
                results.append(top_k_stats)
            
            paths.append(save_results_to_csv(results, f"topk-run{avg}", f"topk-{topk_strategy}-{n}", experiment_name))
            total_results.append(results)
            
        avg_results = average_results(total_results)
        paths.append(save_results_to_csv(avg_results, "topk-avg", f"topk-{topk_strategy}-{n}", experiment_name))
    
    return paths   

def run_topk_experiment_1(gen_data):
    filename = "data/charts5000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    average = 5
    num_of_points = 2
    expirement_name = "TopKExperiment1"
    
    strategies = [BRUTE_FORCE, UNSORTED_PRIORITY_QUEUE, SORTED_PRIORITY_QUEUE, HEAP_PRIORITY_QUEUE, ADAPTABLE_PRIORITY_QUEUE]
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = topk_experiment_custom_1(dataframe, BUILT_IN_DICT, strat, num_of_points, average, expirement_name)

        path_dataframe.to_csv(f"./results/{expirement_name}/topk-experiment-1-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{expirement_name}/topk-experiment-1-paths.csv")

    plot_strategy_comparison_topk(strategies, path_dataframe, "All", expirement_name)
    
def run_topk_experiment_2(gen_data):
    filename = "data/charts20000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    average = 5
    num_of_points = 2
    expirement_name = "TopKExperiment2"

    strategies = [BRUTE_FORCE, SORTED_PRIORITY_QUEUE, HEAP_PRIORITY_QUEUE, ADAPTABLE_PRIORITY_QUEUE]

    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = topk_experiment_custom_1(dataframe, BUILT_IN_DICT, strat, num_of_points, average, expirement_name)

        path_dataframe.to_csv(f"./results/{expirement_name}/topk-experiment-2-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{expirement_name}/topk-experiment-2-paths.csv")

    plot_strategy_comparison_topk(strategies, path_dataframe, "All", expirement_name)

def run_topk_experiment_3(gen_data):
    filename = "data/charts50000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    average = 5
    num_of_points = 2
    expirement_name = "TopKExperiment3"

    strategies = [BRUTE_FORCE, SORTED_PRIORITY_QUEUE, HEAP_PRIORITY_QUEUE, ADAPTABLE_PRIORITY_QUEUE]

    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = topk_experiment_custom_1(dataframe, BUILT_IN_DICT, strat, num_of_points, average, expirement_name)

        path_dataframe.to_csv(f"./results/{expirement_name}/topk-experiment-3-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{expirement_name}/topk-experiment-3-paths.csv")

    plot_strategy_comparison_topk(strategies, path_dataframe, "All", expirement_name)

def run_topk_experiment_4(gen_data):
    filename = "data/charts.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    average = 1
    num_of_points = 1
    expirement_name = "TopKExperiment4"

    strategies = [BRUTE_FORCE, SORTED_PRIORITY_QUEUE, HEAP_PRIORITY_QUEUE, ADAPTABLE_PRIORITY_QUEUE]

    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = topk_experiment_custom_1(dataframe, BUILT_IN_DICT, strat, num_of_points, average, expirement_name, 20)

        path_dataframe.to_csv(f"./results/{expirement_name}/topk-experiment-4-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{expirement_name}/topk-experiment-4-paths.csv")

    plot_strategy_comparison_topk(strategies, path_dataframe, "All", expirement_name)

def run_topk_experiment_5(gen_data):
    filename = "data/charts50000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    average = 5
    experiment_name = "TopKExperiment5"

    strategies = [BRUTE_FORCE, SORTED_PRIORITY_QUEUE, ADAPTABLE_PRIORITY_QUEUE]

    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            results = []
            
            dictionary = initialize_dictionary(BUILT_IN_DICT)
            populate_dictionary_streams(dataframe, dictionary)
            
            for k in range(5, 21, 5):
            
                valid_top_k = create_topk_validation_set(dictionary.copy(), k)
            
                for _ in range(average):
                    top_k_stats = find_top_k(dictionary.copy(), strat, valid_top_k, k)
                    top_k_stats["dict_strategy"] = BUILT_IN_DICT
                    
                    results.append(top_k_stats)
                
                path_dataframe[f"{strat}-{k}"] = [save_results_to_csv(results, f"topk-run", f"topk-{strat}-{k}", experiment_name)]
                
        path_dataframe.to_csv(f"./results/{experiment_name}/topk-experiment-5-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{experiment_name}/topk-experiment-5-paths.csv")
         
    labels = []    
    all_means = [] 

    for strat in strategies:
        for k in range(10, 21, 5):
            col = f"{strat}-{k}"
            if col not in path_dataframe.columns:
                continue

            times = []

            for path in path_dataframe[col].dropna():
                df = pandas.read_csv(path)
                times.extend(df["total_time_s"].tolist())

            if len(times) == 0:
                continue

            mean_time = pandas.Series(times).mean()
            labels.append(f"{str(strat)}-k={k}")
            all_means.append(mean_time)

    plt.figure(figsize=(25, 10))
    plt.bar(labels, all_means)
    plt.xlabel("Top K Strategy")
    plt.ylabel("Average Top K Time (s)")
    plt.title("Experiment 5 — Average Time to find the Top K Artists in Full Dataset")
    plt.tight_layout()
    plt.savefig(f"./results/{experiment_name}/populate-histogram.png")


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
    #run_experiment_4(GEN_DATA)
    #run_experiment_5(GEN_DATA)
    
    #run_optimization_experiment_1(GEN_DATA)
    
    #run_topk_experiment_1(GEN_DATA)
    #run_topk_experiment_2(GEN_DATA)
    #run_topk_experiment_3(GEN_DATA)
    #run_topk_experiment_4(GEN_DATA)
    run_topk_experiment_5(GEN_DATA)

    #
    # find the top k 
    #

    # find the top k
    # find_top_k(dictionary, "bruteforce", k=20, print_output=True)
