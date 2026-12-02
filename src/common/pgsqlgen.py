import re
from src.common.utils import str_not_empty

def pgsqlgen_dump_from_odsjson(odsjson:dict) -> list:
    result = []
    for sheet in odsjson.values():
        for dbname in sheet.keys():
            lines = []
            db = sheet[dbname]
            # ~ MYSQL
            # lines.extend([
            #     'CREATE DATABASE IF NOT EXISTS {};'.format(dbname),
            #     'USE {};'.format(dbname)
            # ])
            # ~ PGSQL
            lines.extend([
                "SELECT 'CREATE DATABASE {}' ".format(dbname),
                "WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = '{}')\gexec".format(dbname),
                '\c {}'.format(dbname)
            ])
            for table in db['tables']:
                table_name = table['name']
                lines.append(
                    'CREATE TABLE IF NOT EXISTS {} ('.format(table_name)
                )
                table_indexes = []
                col_indexes = []
                for col in table['cols']:
                    if col['index'] == 'PK':
                        table_indexes.append(
                            '    CONSTRAINT "pk_{}" PRIMARY KEY ("{}"),'.format(table_name, col['name'])
                        )
                    elif col['index'] == 'INDEX':
                        col_indexes.append(
                            'CREATE INDEX IF NOT EXISTS "idx_{}_{}" ON {}({});'.format(
                                table_name, col['name'], table_name, col['name']
                            )
                        )
                    col_type = col['type']
                    col_relation = col['relation']
                    relation = ''
                    col_null = 'NOT NULL'
                    if str_not_empty(col_relation):
                        re_result = re.findall(r'M:O:(NULL|DEL|RESTRICT)\((\w+)\.(\w+)\)', col_relation)
                        if re_result:
                            re_result_on_relation = {
                                'NULL': 'SET NULL',
                                'DEL': 'CASCADE',
                                'RESTRICT': 'RESTRICT'
                            }
                            relation = 'REFERENCES {}({}) ON DELETE {}'.format(
                                re_result[0][1], re_result[0][2], re_result_on_relation[re_result[0][0]]
                            )
                            if re_result[0][0] == 'NULL':
                                col_null = 'NULL'
                    lines.append(
                        '    {} {} {} {},'.format(col['name'], col_type, col_null, relation)
                    )
                if table_indexes:
                    lines.extend(table_indexes)
                lines[-1] = lines[-1].rstrip(',')
                lines.append(');')
                # col_indexes
                if col_indexes:
                    lines.extend(col_indexes)
                lines.append('')
            #end for table
            result.append({
                'name': dbname,
                'dump': lines
            })
        #end for dbname
    #end for sheet
    return result
