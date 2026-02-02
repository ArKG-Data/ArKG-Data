# Archaeology Knowledge Graph (ArKG) Chile Data 

ArKG is an interdisciplinary initiative between Archaeology, Physics, and Computer Science that seeks to organize, systematize, visualize, and openly distribute archaeological dates from Chile.

## Setup

Create and activate a virtual environment, then install dependencies:

```
python -m venv .venv
source .venv/bin/activate  

pip install -r requirements.txt
```

## Usage

### Input data

Before running the script, create an `input/` directory in the root of the repository and place all `.xlsx` files inside it:

```
root/
├─ input/
│ ├─ file1.xlsx
│ ├─ file2.xlsx
│ └─ ...
├─ process.py
├─ main.py
├─ requirements.txt
└─ ...
```

Only `.xlsx` files located in the `input/` folder will be processed.

 All generated ttls will be written to the `output/` directory.

### Running the program

With the virtual environment activated, run:

```
python main.py TEST_FLAG
```


Where `TEST_FLAG` must be either `True` or `False`:

- `True` — write prefixes at the beginning of each `.ttl` file.
- `False` — do not write prefixes.
