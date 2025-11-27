# Your name
# Which assignment/problem this is
# The date that the code was written
# A description of what the program does

import sys
from dictionary_population_experiments import *
from topk_experiments import *

##################
# MAIN FUNCTION  #
##################
    
if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Please provide an experiment number.")
        sys.exit(1)

    try:
        exp_num = int(sys.argv[1])
    except ValueError:
        print("Argument must be an integer.")
        sys.exit(1)

    GEN_DATA = True
    
    if exp_num == 1:
        run_experiment_1(GEN_DATA)
        
    if exp_num == 2:
        run_experiment_2(GEN_DATA)
    
    if exp_num == 3:
        run_experiment_3(GEN_DATA)
        
    if exp_num == 4:
        run_experiment_4(GEN_DATA)
        
    if exp_num == 5:
        run_experiment_5(GEN_DATA)
    
    if exp_num == 6:
        run_optimization_experiment_1(GEN_DATA)
    
    if exp_num == 7:
        run_topk_experiment_1(GEN_DATA)
        
    if exp_num == 8:
        run_topk_experiment_2(GEN_DATA)
        
    if exp_num == 9:
        run_topk_experiment_3(GEN_DATA)
        
    if exp_num == 10:
        run_topk_experiment_4(GEN_DATA)
        
    if exp_num == 11:
        run_topk_experiment_5(GEN_DATA)