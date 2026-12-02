import re
import pyexcel_ods3 as ods

from src.common.utils import (
    list2d_at, list_at, list_not_empty,
    str_not_empty, str_empty,
)

def read_odsdata_from_file(filepath: str):
    return ods.get_data(filepath)

def odsdata_get_valid_dbname(col_value):
    if isinstance(col_value, str):
        value = col_value.strip()
        if bool(re.fullmatch(r'\w{2,64}', value)):
            return value
    return None

def odsdata_parse_table(pagedata, y, x) -> dict:
    result = {
        'is_valid' : False,
        'name': '',
        'cols': [] # {index, name, type}
    }
    result['name'] = list2d_at(pagedata, y, x+1)
    if str_empty(result['name']):
        return result
    r_is_stopword = r'^(TABLE|DATABASE)$'
    j = y+1
    while j < len(pagedata):
        row = pagedata[j]
        col_index = list_at(row, x, default_value='')
        col_name = list_at(row, x+1, default_value='')
        col_type = list_at(row, x+2, default_value='')
        col_relation = list_at(row, x+3, default_value='')
        if str_not_empty(col_name) and str_not_empty(col_type):
            result['cols'].append({
                'index': col_index,
                'name': col_name,
                'type': col_type,
                'relation': col_relation
            })
        if (str_empty(col_name) or
            re.match(r_is_stopword, col_index) or
            re.match(r_is_stopword, col_name) or
            re.match(r_is_stopword, col_type)):
            break
        j += 1
    result['is_valid'] = list_not_empty(result['cols'])
    return result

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
        while y + 1 < len(page_data):
            y += 1
            row = page_data[y]
            for x, col in enumerate(row):
                if mode == mode_find_db:
                    if col == 'DATABASE':
                        dbname = odsdata_get_valid_dbname(list_at(row, x+1))
                        if dbname:
                            current_db = {
                                'name': dbname,
                                'tables': []
                            }
                            mode = mode_find_table
                            break
                elif mode == mode_find_table:
                    if col == 'TABLE' and current_db:
                        table = odsdata_parse_table(page_data, y, x)
                        if table['is_valid']:
                            current_db['tables'].append(table) # pylint: disable=unsubscriptable-object
                    elif col == 'DATABASE':
                        mode = mode_find_db
                        if current_db:
                            result_page[current_db['name']] = current_db
                            current_db = None
                        y -= 1
                        break
        # end while
        if current_db:
            result_page[current_db['name']] = current_db
            current_db = None
        if result_page:
            result[page_name] = result_page
    # end for
    return result
