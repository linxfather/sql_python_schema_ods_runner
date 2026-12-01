import json

# arg1 = sys.argv[1] if len(sys.argv) > 1 else None
# arg2 = sys.argv[2] if len(sys.argv) > 2 else None

def list_has(l, index):
    return isinstance(l, list) and len(l) > index

def list2d_has(l, i, j):
    if list_has(l, i):
        return list_has(l[i], j)
    return False

def list_at(l, i, default_value = None):
    if list_has(l, i):
        return l[i]
    return default_value

def list2d_at(l: list, i, j, default_value = None):
    if list2d_has(l, i, j):
        return l[i][j]
    return default_value

def list_not_empty(l):
    return isinstance(l, list) and len(l) > 0 

def str_not_empty(s):
    return isinstance(s, str) and len(s) > 0

def str_empty(s):
    return not str_not_empty(s)

def json_str(data) -> str:
    if isinstance(data, list) or isinstance(data, dict):
        return json.dumps(data, indent=2)
    return '{}'

def json_dict(data_str) -> dict:
    result = None
    if isinstance(data_str, str):
        try:
            result = json.loads(data_str)
            if isinstance(result, dict):
                return result
        except json.JSONDecodeError as e:
            return {}
    return {}
