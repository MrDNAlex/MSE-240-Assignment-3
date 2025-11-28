# Alexandre Dufresne-Nappert
# Assignment 3
# Nov 26 2025
# File Containing Plotting Helper Functions

# Imports
import matplotlib.pyplot as plt
import pandas
import os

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

def plot_subplots_topk(paths : list[str], colors: list, labels: list[str]):
    """plot_subplots_topk
    
    Common function for plotting all subplots of topk experiments

    Args:
        paths (list[str]): list of file paths of Data to plot
        colors (list): List of colors for each of the plotted files
        labels (list[str]): List of labels for each of the plotted files
    """
    
    ns_to_ms = float(1)/float(1000000)
    fig, axes = plt.subplots(2, 1, figsize=(16, 20))
    
    # Plot all Data from the files generated 
    for i in range(len(paths)):
    
        dataframe = pandas.read_csv(paths[i])
        x_axis = dataframe['k']
        bad_rows = dataframe[dataframe['valid_top_k'] == False]
        bad_x = bad_rows['k']
        bad_y = bad_rows['total_time_s']
        bad_y_opp = bad_rows['operation_time_total_ns']
    
        # Total Time
        axes[0].plot(x_axis, dataframe['total_time_s'], color=colors[i], label=labels[i])
        axes[0].set_xlabel("Number of Top Artists")
        axes[0].set_ylabel("Total Time to Find Top K Artists (seconds)")
        axes[0].legend()
        
        # Operational Time
        axes[1].plot(x_axis, dataframe['operation_time_total_ns']*ns_to_ms, color=colors[i], label=labels[i])
        axes[1].set_xlabel("Number of Top Artists")
        axes[1].set_ylabel("Total Time of Operations to Find Top K Artists (ms)")
        axes[1].legend()
        
        if not bad_rows.empty:
            axes[0].scatter(bad_x, bad_y, color='red', s=75, label="Invalid TopK")
            axes[1].scatter(bad_x, bad_y_opp*ns_to_ms, color='red', s=75, label="Invalid TopK")
        
def plot_single_strategy(paths : list[str]):
    """plot_single_strategy
    
    Makes a Giant Plot with Subplots of all Data that can be compared Where all X Values are the Number of Sampled Songs and the Y Values are the Timings and Number of Lookups or Adding for Dictionary operations
    
    Parameters:
        paths (list[str]): The list of file paths for the Strategy data to plot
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

def plot_strategy_comparison(strategies: list[str], path_dataframe: pandas.DataFrame, title_suffix: str, experiment_name: str):
    """plot_strategy_comparison

    Plots different types of Strategies to use for Comparison

    Args:
        strategies (list[str]): The Strategies that should be compared and plotted
        path_dataframe (pandas.DataFrame): The data frame containing the path to all the files to plot
        title_suffix (str): Additional suffix to add to the Title
        experiment_name (str): Name of the Experiment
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
    plt.suptitle(f"Comparison of the Averages of Similar typed Dictionary Population ({title_suffix}) ({experiment_name})")
    plt.tight_layout()
    plt.savefig(f"./results/{experiment_name}/comparison-{title_suffix.replace(" and ", "-")}.png")
    plt.close()
    
def plot_strategy_comparison_topk(strategies: list[str], path_dataframe: pandas.DataFrame, title_suffix: str, experiment_name: str):
    """plot_strategy_comparison

    Plots different types of Strategies to use for Comparison

    Args:
        strategies (list[str]): The Strategies that should be compared and plotted
        path_dataframe (pandas.DataFrame): The data frame containing the path to all the files to plot
        title_suffix (str): Additional suffix to add to the Title
        experiment_name (str): Name of the Experiment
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
            dir_name = os.path.dirname(path)
            labels.append(f"{strat}-avg-{dir_name.split("-")[-1]}" if "avg" in path else f"{strat}-run-{index}")
            index += 1
    
    # Get some pretty colours
    cmap = plt.get_cmap('magma')
    total = (len(paths))
    colors = []
    for i in range(len(paths)):
        colors.append(cmap(i / total))
    
    # Plot the Data
    plot_subplots_topk(paths, colors, labels)
    
    # Add Titles and Save Plots
    plt.suptitle(f"Comparison Different Datastructures to Find the Top K Artists ({title_suffix}) ({experiment_name})")
    plt.tight_layout()
    plt.savefig(f"./results/{experiment_name}/comparison-{title_suffix.replace(" and ", "-")}.png")
    plt.close()