import pyexcel_ods3 as ods
import re
from src.common.utils import *

def read_odsdata_from_file(filepath: str):
    return ods.get_data(filepath)

def odsdata_get_pages_names(odsdata) -> list:
    return list(odsdata.keys())

def odsdata_page_parse_databases_names(odsdata, page_name: str) -> list:
    page_data = odsdata[page_name]
    result = []
    for row in page_data:
        dbName = False
        for col in row:
            if col == 'DATABASE':
                dbName = True
                continue
            if dbName:
                if len(col) > 0:
                    result.append(col)
                dbName = False
                continue
        #end for
    #end for
    return result

def odsdata_parse_table(pagedata, y, x) -> dict:
    result = {
        'is_valid' : False,
        'name': '',
        'cols': [] # {index, name, type}
    }
    result['name'] = list2d_at(pagedata, y, x+1)
    if str_empty(result['name']):
        return result
    j = y+1
    while while_list_has(pagedata, j):
        row = pagedata[j]
        col_index = list_at(row, x, default_value='')
        col_name = list_at(row, x+1, default_value='')
        col_type = list_at(row, x+2, default_value='')
        if str_not_empty(col_name) and str_not_empty(col_type):
            result['cols'].append({
                'index': col_index,
                'name': col_name,
                'type': col_type
            })
        if str_empty(col_name):
            break
        j += 1
    result['is_valid'] = list_not_empty(result['cols'])
    return result

def odsdata_page_parse_database_tables(
    odsdata,
    page_name: str,
    database_name: str
) -> list:
    result = []
    page_data = odsdata[page_name]
    parse_tables = False
    for y, row in enumerate(page_data):
        for x, col in enumerate(row):
            if parse_tables:
                if col == 'TABLE':
                    table = odsdata_parse_table(page_data, y, x)
                    if table['is_valid']:
                        result.append(table)
                    continue
            elif col == 'DATABASE':
                if list_has(row, x+1):
                    if row[x+1] == database_name:
                        parse_tables = True
                        break
        # end for
    # end for
    return result

def get_valid_dbname(col_value):
    if isinstance(col_value, str):
        value = col_value.strip()
        if bool(re.fullmatch(r'\w{2,64}', value)):
            return value
    return None

def odsdata_parse_databases(odsdata) -> dict:
    result = {}
    mode_find_db = 1
    mode_find_table = 2
    for page_name in odsdata.keys():
        page_data = odsdata[page_name]
        result_page = {}
        current_db = None
        mode = mode_find_db
        y = -1
        while while_list_has(page_data, y+1):
            y += 1
            row = page_data[y]
            for x, col in enumerate(row):
                if mode == mode_find_db:
                    if col == 'DATABASE':
                        dbname = get_valid_dbname(list_at(row, x+1))
                        if dbname:
                            current_db = {
                                'name': dbname,
                                'tables': []
                            }
                            mode = mode_find_table
                            break
                elif mode == mode_find_table:
                    if col == 'TABLE':
                        table = odsdata_parse_table(page_data, y, x)
                        if table['is_valid']:
                            current_db['tables'].append(table)
                    elif col == 'DATABASE':
                        mode = mode_find_db
                        if current_db:
                            result_page[current_db['name']] = current_db
                            current_db = None
                        y -= 1
                        break
                # end if mode
            # end for x, col
        # end while
        if current_db:
            result_page[current_db['name']] = current_db
            current_db = None
        if result_page:
            result[page_name] = result_page
    # end for
    return result

