# Alexandre Dufresne-Nappert
# Assignment 3
# Nov 26 2025
# File Containing Dictonary Manipulation Helper Functions

# Imports
from constants import *
import ast
import time
import os
import pandas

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


def populate_dictionary(dataframe: pandas.DataFrame, dictionary) -> dict:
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

def populate_dictionary_streams(dataframe: pandas.DataFrame, dictionary) -> dict:
    """populate_dictionary_streams

    Args:
        dataframe (pandas.DataFrame): The Dataframe containing Top Charts
        dictionary (dict): The Dictionary to Populate with the Streams per Artist
    """
    
    for i in range(len(dataframe["artists"])):
        artist_list = ast.literal_eval(dataframe["artists"][i])
        for artist in artist_list:
            artist_in_dictionary = (artist in dictionary)
            
            if artist_in_dictionary:
                dictionary[artist] += dataframe["streams"][i]
            else:
                dictionary[artist] = dataframe["streams"][i]
                
def save_results_to_csv(results : list[dict], prefix : str, dir: str, experiment_name: str):
    """ save_results
        saves the results of an experiment to ./results/

        results (list[dict]): a list a dictionaries representing each row in the results
        prefix (str): a string for the file prefix
        dir (str): The Name of the Directory to store the files in
        experiment_name (str): Name of the Experiment, acts as another Folder Name
    """
    
    if not os.path.exists(f"./results/"):
        os.mkdir(f"./results/")
        
    if not os.path.exists(f"./results/{experiment_name}"):
        os.mkdir(f"./results/{experiment_name}")
    
    if not os.path.exists(f"./results/{experiment_name}/{dir}/"):
        os.mkdir(f"./results/{experiment_name}/{dir}/")
        
    path = f"results/{experiment_name}/{dir}/{prefix.strip()}-{time.strftime('%Y-%m-%d-%H-%M-%S')}.csv"
    
    topk_results_df = pandas.DataFrame(results)
    topk_results_df.to_csv(path, index=False)
    
    return path

def average_results(results: list[list[dict]]):
    """average_results
    
    Creates an average data set list from a list of multiple runs
    
    Parameters:
        results (list[list[dict]]): List of the Lists of Dictionaries for an experiments results
    
    Returns:
        avg_results (list[dict]): A List of Dictionary with the averaged results 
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
            
            # Check and Make sure all Bools are True, if not assign False
            if isinstance(results[0][0][key], bool):
                avg_row[key] = all(results[j][i][key] for j in range(avg_count))
                continue
            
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