from process import Process
from pathlib import Path
import sys

def parse_bool(value):
    if value.lower() in ("true", "1", "yes", "y"):
        return True
    if value.lower() in ("false", "0", "no", "n"):
        return False
    
    raise ValueError("TEST_FLAG must be True or False")


def main():

    if len(sys.argv) <= 1:
        print(f'How to use: python {sys.argv[0]} TEST_FLAG')
        print('Where TEST_FLAG indicates if you want to write the prefixes at the start of each ttl file.')
        print('The .xlsx files must be in the input folder.')
        return

    files = []
    input_dir = Path('input')

    for file in input_dir.glob('*.xlsx'):
        files.append(file)

    # 142 is hardcoded for now , it corresponds to the number from which the new datings without lab code begin 
    # it begins from 142 now
    process = Process(142, testFlag=parse_bool(sys.argv[1]))

    for file in files: 
        process.readExcel(file)
        name = file.name.split('.')[0]
        process.writeDatingsTTL(name)
        process.writeSitesTTL(name)
        process.writeLabelsTTL(name)

    return


if __name__ == "__main__":
    main()