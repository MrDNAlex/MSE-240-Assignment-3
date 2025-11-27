#!/bin/bash

# ------------------------------------
# Run experiments 1 → 11 in background
# Each experiment runs:
#    python main.py <exp_num>
# Output is saved in logs/exp_<n>.log
# ------------------------------------

# 1. Make logs directory
mkdir -p logs

# 2. List of experiment indices
experiments=(1 2 3 4 5 6 7 8 9 10 11)

# 3. Loop and run each experiment in the background
for exp in "${experiments[@]}"; do
    echo "Launching experiment $exp..."
    python main.py "$exp" > "exp_${exp}.log" 2>&1 &
    echo " -> Started exp $exp with PID $!"
done

echo "All experiments launched in background."
echo "Logs stored in: ./logs/"