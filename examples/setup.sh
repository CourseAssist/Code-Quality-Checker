#!/usr/bin/env bash
# Gradescope autograder setup script
#
# This script is run once when the autograder Docker image is built.
# Install all dependencies here.

set -e

echo "Setting up autograder environment..."

# Update package lists
apt-get update

# Install C++ compiler and tools
apt-get install -y \
    g++ \
    make \
    cmake \
    clang-tidy \
    valgrind

# Install Python dependencies
pip3 install --upgrade pip

# Install the gradescope-ai-grader package
# Option 1: From PyPI (when published)
# pip3 install gradescope-ai-grader

# Option 2: From local wheel (include in source/)
# pip3 install /autograder/source/gradescope_ai_grader-0.1.0-py3-none-any.whl

# Option 3: From source (include package in source/)
pip3 install /autograder/source/gradescope-ai-grader/

# Install additional requirements if needed
if [ -f /autograder/source/requirements.txt ]; then
    pip3 install -r /autograder/source/requirements.txt
fi

echo "Setup complete!"
