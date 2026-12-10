import sqlite3
import flask


app = flask.Flask(__name__)
DB_NAME = 'warehouse.db'


def init_db():
    with open('schema.sql', encoding='utf-8') as schema_file:
        with sqlite3.connect(DB_NAME) as conn:
            conn.executescript(schema_file.read())
            print('База инициализирована')


@app.route('/', methods=['GET'])
def GET_index():
    return flask.render_template('index.html')


@app.route('/stores', methods=['GET'])
def GET_stores():
    district = flask.request.args.get('district', default='', type=str)
    filter_by_district = ''

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        district_where = ''
        if district != '':
            cursor.execute(f"SELECT district FROM stores WHERE store_id = '{district}'")
            filter_reply = cursor.fetchone()
            print(f"Filtering request reply: {filter_reply}")
            filter_by_district  = filter_reply[0]
            district_where = f"WHERE district='{filter_by_district}'"

        cursor.execute(f"SELECT store_id, district, address FROM stores {district_where} ORDER BY district DESC")
        stores = cursor.fetchall()

    return flask.render_template('stores.html', stores=stores, filter_by_district=filter_by_district)


@app.route('/cat', methods=['GET'])
def GET_cat():
    dept = flask.request.args.get('department', default='', type=str)

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(f"SELECT department FROM products GROUP BY department")
        departments = cursor.fetchall()
        print(departments)

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        query = f"SELECT product_id, product_name, department, units_per_pack, price_per_pack FROM products"
        if dept != '':
            query = query + f" WHERE department = '{dept}'"
        cursor.execute(query)
        goods = cursor.fetchall()

    return flask.render_template('cat.html', goods=goods, departments=departments)



@app.route('/ops', methods=['GET'])
def GET_ops():
    store = flask.request.args.get('store', default='', type=str)
    filter = flask.request.args.get('filter', default='', type=str)
    page = flask.request.args.get('page', default=0, type=int)

    with sqlite3.connect(DB_NAME) as conn:
        PAGE_SIZE = 10

        cursor = conn.cursor()

        where = []
        if store != '':
            where += [f"o.store_id='{store}'"]

        if filter != '':
            if filter == 'arrivals':
                where += [f"o.operation_type='Поступление'"]
            elif filter == 'sales':
                where += [f"o.operation_type='Продажа'"]

        where_req = ' AND '.join(where)# Это не тот JOIN, это строки в питоне

        query_count = f"SELECT COUNT(o.id) FROM operations o" # todo WHERE o.store_id={store} {filter_by_type}
        if where_req != '':
            query_count += " WHERE " + where_req
        cursor.execute(query_count)
        page_count = (int(cursor.fetchall()[0][0]) + PAGE_SIZE - 1) // PAGE_SIZE # округление вверх

        offset = PAGE_SIZE * page
        query = f"SELECT o.id, o.operation_type, p.product_name, o.op_date, o.packs_qty, o.packs_qty * p.price_per_pack, s.address" + \
        f" FROM operations o, products p, stores s " + \
        f" WHERE o.product_id=p.product_id AND o.store_id=s.store_id"
        if where_req != '':
            query += " AND " + where_req
        query += f" LIMIT 10 OFFSET {offset}"

        print(query)
        cursor.execute(query)
        operations = cursor.fetchall()

    return flask.render_template('ops.html', operations=operations, page=page, page_count=page_count)


init_db()
app.run(debug=True, port=8000)
