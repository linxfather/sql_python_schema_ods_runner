import sys
import os
from src.common.utils import json_str
from src.common.odsdbreader import read_odsdata_from_file, odsdata_parse_databases

arg1 = sys.argv[1] if len(sys.argv) > 1 else ''
arg2 = sys.argv[2] if len(sys.argv) > 2 else ''

if arg1 == 'method1':
    if os.path.exists(arg2):
        odsdata = read_odsdata_from_file(arg2)
        jsonresult = odsdata_parse_databases(odsdata)
        print(json_str(jsonresult))
    else:
        print("ERR: file not found", arg2)
    sys.exit()

# HELP
print('  python3 -m examples.ods_json method1 <odsfile.ods>')
