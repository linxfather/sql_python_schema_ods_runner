import pyexcel_ods3 as ods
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
    while list_has(pagedata, j):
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

