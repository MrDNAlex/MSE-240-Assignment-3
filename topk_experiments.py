# Alexandre Dufresne-Nappert
# Assignment 3
# Nov 26 2025
# File Containing Top K Experiments and Helper Functions

# Imports
from plotting import *
from dataset_gen import *
from dictionary_manipulation import *

###############
# CORE LOGIC  #
###############

def create_topk_validation_set(dictionary: dict, k: int):
    """create_topk_validation_set

    Creates a Dictionary that has the Brute Force Top K Artists, used to validate against other structures

    Args:
        dictionary (dict): The Dictionary Containing all Artistst to Filter from
        k (int): Number of Top Artists 

    Returns:
        top_k (dict): The Top K Artistst in a Dictionary
    """
    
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
    """is_valid_topk

    Args:
        valid_top_k (dict): The Dictionary that is the Valid Top K Dataset
        priority_queue (dict): Priority Queue to Evaluate if it has the Top K Dataset

    Returns:
        bool: True if the Priority Queue has the correct Top K Artistst
    """
    
    pq_topk = initialize_dictionary(BUILT_IN_DICT)
    
    for _ in range(len(priority_queue)):
        streams, artist = priority_queue.remove_min()
        pq_topk[artist] = streams
    
    return valid_top_k == pq_topk
    
def run_priority_queue(pq, dictionary: dict, time_stats: dict, k: int):
    """run_priority_queue

    Args:
        pq (Priority Queue): The Priority Queue to fill with Top K Artists
        dictionary (dict): The Dictionary containing the Artist Dataset
        time_stats (dict): The Time Stats to Fill Info into
        k (int): Number of Top Artists
    """
    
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

def find_top_k(dictionary: dict, strategy: str, valid_top_k: dict, k=20) -> dict:
    """ find_top_k
        Finds the top k Spotify artists from a populated dictionary/map object

        dictionary (dict): A populated dictionary/map object
        strategy (str): Name of the Startegy to use
        valid_top_k (dict): Dictionary containing the Correct Top K Artists
        k (int): the number of top artists to find (default 20)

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
            
            top_artist = ""
            top_streams = -1
            for artist in dictionary.keys():
                opp_start_time = time.process_time_ns()
                streams = dictionary[artist]
                if streams >= top_streams:
                    top_artist = artist
                    top_streams = streams
                opp_end_time = time.process_time_ns()
                
                time_stats['operation_time_total_ns'] += opp_end_time - opp_start_time
                
            opp_start_time = time.process_time_ns()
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

def topk_experiment_custom_1(dataframe: pandas.DataFrame, dictionary_strategy: str, topk_strategy: str, num_data_points: int, average: int, experiment_name: str, max_k: int = 101):
    """topk_experiment_custom_1

    Args:
        dataframe (pandas.DataFrame): Dataframe containing all the Artists
        dictionary_strategy (str): Name of the Dictionary Strategy to Use
        topk_strategy (str): Name of the Top K Startegy to use
        num_data_points (int): Number of times to split the Dataset
        average (int): Number of times to average the results over
        experiment_name (str): Name of the Experiment
        max_k (int, optional): Number of Max K Artists to Look for. Defaults to 101.

    Returns:
        [str]: Array of Paths to the Files Containing the Data to plot
    """
    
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

def run_topk_experiment_1(gen_data: bool):
    """run_topk_experiment_1
    
    Runs a Top K Experiment on all Strategies using the 5k Dataset

    Args:
        gen_data (bool): Whether to Generate the Data or Not
    """
    filename = "data/charts5000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    average = 5
    num_of_points = 1
    expirement_name = "TopKExperiment1"
    
    strategies = [BRUTE_FORCE, UNSORTED_PRIORITY_QUEUE, SORTED_PRIORITY_QUEUE, HEAP_PRIORITY_QUEUE, ADAPTABLE_PRIORITY_QUEUE]
    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = topk_experiment_custom_1(dataframe, BUILT_IN_DICT, strat, num_of_points, average, expirement_name, 2501)

        path_dataframe.to_csv(f"./results/{expirement_name}/topk-experiment-1-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{expirement_name}/topk-experiment-1-paths.csv")

    plot_strategy_comparison_topk(strategies, path_dataframe, "All Strategies", expirement_name)
    
def run_topk_experiment_2(gen_data: bool):
    """run_topk_experiment_2
    
    Runs a Top K Experiment on all Strategies except for Unsorted Priority Queue using the 20k Dataset

    Args:
        gen_data (bool): Whether to Generate the Data or Not
    """
    filename = "data/charts20000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    average = 5
    num_of_points = 1
    expirement_name = "TopKExperiment2"

    strategies = [BRUTE_FORCE, SORTED_PRIORITY_QUEUE, HEAP_PRIORITY_QUEUE, ADAPTABLE_PRIORITY_QUEUE]

    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = topk_experiment_custom_1(dataframe, BUILT_IN_DICT, strat, num_of_points, average, expirement_name, 2501)

        path_dataframe.to_csv(f"./results/{expirement_name}/topk-experiment-2-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{expirement_name}/topk-experiment-2-paths.csv")

    plot_strategy_comparison_topk(strategies, path_dataframe, f"{BRUTE_FORCE}, {SORTED_PRIORITY_QUEUE}, {HEAP_PRIORITY_QUEUE}, {ADAPTABLE_PRIORITY_QUEUE}", expirement_name)

def run_topk_experiment_3(gen_data: bool):
    """run_topk_experiment_3
    
    Runs a Top K Experiment on all Strategies except for Unsorted Priority Queue using the 50k Dataset

    Args:
        gen_data (bool): Whether to Generate the Data or Not
    """
    filename = "data/charts50000.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    average = 5
    num_of_points = 1
    expirement_name = "TopKExperiment3"

    strategies = [BRUTE_FORCE, SORTED_PRIORITY_QUEUE, HEAP_PRIORITY_QUEUE, ADAPTABLE_PRIORITY_QUEUE]

    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = topk_experiment_custom_1(dataframe, BUILT_IN_DICT, strat, num_of_points, average, expirement_name, 2501)

        path_dataframe.to_csv(f"./results/{expirement_name}/topk-experiment-3-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{expirement_name}/topk-experiment-3-paths.csv")

    plot_strategy_comparison_topk(strategies, path_dataframe, f"{BRUTE_FORCE}, {SORTED_PRIORITY_QUEUE}, {HEAP_PRIORITY_QUEUE}, {ADAPTABLE_PRIORITY_QUEUE}", expirement_name)

def run_topk_experiment_4(gen_data: bool):
    """run_topk_experiment_4
    
    Runs a Top K Experiment on all Strategies except for Unsorted Priority Queue using the Full Dataset

    Args:
        gen_data (bool): Whether to Generate the Data or Not
    """
    filename = "data/charts.csv" # small file for debugging
    dataframe = pandas.read_csv(filename, encoding="latin1")
    average = 1
    num_of_points = 1
    expirement_name = "TopKExperiment4"

    strategies = [BRUTE_FORCE, SORTED_PRIORITY_QUEUE, HEAP_PRIORITY_QUEUE, ADAPTABLE_PRIORITY_QUEUE]

    if gen_data:
        path_dataframe = pandas.DataFrame()

        for strat in strategies:
            path_dataframe[strat] = topk_experiment_custom_1(dataframe, BUILT_IN_DICT, strat, num_of_points, average, expirement_name, 2501)

        path_dataframe.to_csv(f"./results/{expirement_name}/topk-experiment-4-paths.csv", index=False)

    # Plot Data
    path_dataframe = pandas.read_csv(f"./results/{expirement_name}/topk-experiment-4-paths.csv")

    plot_strategy_comparison_topk(strategies, path_dataframe, f"{BRUTE_FORCE}, {SORTED_PRIORITY_QUEUE}, {HEAP_PRIORITY_QUEUE}, {ADAPTABLE_PRIORITY_QUEUE}", expirement_name)

def run_topk_experiment_5(gen_data: bool):
    """run_topk_experiment_5
    
    Runs a Top K Experiment on the top 3 Strategies, and generates a Histogram of the Average time to find the Top K using the Full Dataset

    Args:
        gen_data (bool): Whether to Generate the Data or Not
    """
    filename = "data/charts.csv" # small file for debugging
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