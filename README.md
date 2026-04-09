# What's the Scope

A CLI tool to fetch the scope of Sherlock audit contests.

## Setup

1. Clone the repo
git clone https://github.com/yaioxy/getscope.git
cd getscope

2. Install dependency
pip install requests --break-system-packages

## Usage

List all contests and pick one:
python3 scope.py

Grab directly by name:
python3 scope.py "Flying Tulip"

The scope will be saved as scope.txt in the same folder.
