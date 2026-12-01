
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
                for col in table['cols']:
                    if col['index'] == 'PK':
                        table_indexes.append(
                            '    CONSTRAINT "PK_{}" PRIMARY KEY ("{}"),'.format(table_name, col['name'])
                        )
                    col_type = col['type']
                    lines.append(
                        '    {} {} NOT NULL,'.format(col['name'], col_type)
                    )
                if table_indexes:
                    lines.extend(table_indexes)
                lines[-1] = lines[-1].rstrip(',')
                lines.append(');')
            #end for table
            result.append({
                'name': dbname,
                'dump': lines
            })
        #end for dbname
    #end for sheet
    return result
