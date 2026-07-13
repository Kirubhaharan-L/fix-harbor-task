#!/bin/bash
# Dynamically find the exact directory where Harbor mounted this test script
TEST_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Run pytest on the python file located in that exact same directory
pytest "$TEST_DIR/test_outputs.py" --ctrf /logs/verifier/ctrf.json

# Capture the exit code of pytest to determine the reward
if [ $? -eq 0 ]; then
    echo -n "1" > /logs/verifier/reward.txt
else
    echo -n "0" > /logs/verifier/reward.txt
fi