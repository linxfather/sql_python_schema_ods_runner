
def pgsqlgen_dump_from_odsjson(odsjson:dict) -> list:
    result = []
    result.append(list(odsjson.keys()))
    return result
