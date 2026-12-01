import sys
import os
from src.common.utils import json_dict, json_str, list_at
from src.common.pgsqlgen import pgsqlgen_dump_from_odsjson

arg1 = list_at(sys.argv, 1, default_value='')
arg2 = list_at(sys.argv, 2, default_value='')

if arg1 == 'method1':
    json_file = arg2
    if os.path.exists(json_file):
        with open(json_file, 'r', encoding="utf-8") as f:
            odsjson = json_dict(f.read())
            sql_lines = pgsqlgen_dump_from_odsjson(odsjson)
            print(json_str(sql_lines))
    else:
        print("ERR: file not found", arg2)
    sys.exit()

# HELP
print('  python3 -m examples.json_sql method1 <file.json>')
