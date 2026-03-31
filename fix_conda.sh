#!/bin/bash
# Step 1: Remove broken uppercase Anaconda3 lines from .bashrc
sed -i '/Anaconda3/d' ~/.bashrc

# Step 2: Initialize conda with correct lowercase path
eval "$('/c/ProgramData/anaconda3/Scripts/conda.exe' 'shell.bash' 'hook')"

# Step 3: Make it permanent
echo 'eval "$(/c/ProgramData/anaconda3/Scripts/conda.exe shell.bash hook)"' >> ~/.bashrc

echo "Done! Conda is now configured. Close and reopen your terminal."
