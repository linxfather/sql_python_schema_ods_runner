import pyexcel_ods3 as ods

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
