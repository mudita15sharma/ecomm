from django.db import connection


class UserService:

    def next_pk(self):
        pk = 0
        with connection.cursor() as cursor:
            sql = "select max(id) from indutrading"
            cursor.execute(sql)
            result = cursor.fetchall()
        connection.close()
        for data in result:
            if data[0] is not None:
                pk = data[0]
        return pk + 1

    def add(self, data):
        f = data['firstname']
        l = data['lastname']
        e = data['loginid']
        p = data['password']
        d = data['dob']
        a = data['address']

        sql = "insert into indutrading values((%s), (%s), (%s), (%s), (%s), (%s), (%s))"
        data = [UserService.next_pk(self), f, l, e, p, d, a]
        cursor = connection.cursor()
        cursor.execute(sql, data)
        connection.commit()
        connection.close()

    def update(self, data):
        f = data['firstname']
        l = data['lastname']
        e = data['loginid']
        p = data['password']
        d = data['dob']
        a = data['address']
        i = data['id']

        sql = "update indutrading set firstName = (%s), lastName = (%s), loginId = (%s), password = (%s), dob = (%s), address = (%s) where id = (%s)"
        data = [f, l, e, p, d, a, i]
        cursor = connection.cursor()
        cursor.execute(sql, data)
        connection.commit()
        connection.close()

    def delete(self, id):
        sql = "delete from indutrading where id = (%s)"
        data = [id]
        cursor = connection.cursor()
        cursor.execute(sql, data)
        connection.commit()
        connection.close()

    def auth(self, loginid, password):
        sql = "select * from indutrading where loginid = (%s) and password = (%s)"
        data = [loginid, password]
        cursor = connection.cursor()
        cursor.execute(sql, data)
        result = cursor.fetchall()
        columnName = ("id", "firstname", "lastname", "loginid", "password", "dob", "address")
        res = []
        for x in result:
            print({columnName[i]: x[i] for i, _ in enumerate(x)})
            res.append({columnName[i]: x[i] for i, _ in enumerate(x)})
        return res

    def get(self, id):
        sql = "select * from indutrading where id = (%s)"
        data = [id]
        cursor = connection.cursor()
        cursor.execute(sql, data)
        result = cursor.fetchall()
        columnName = ("id", "firstname", "lastname", "loginid", "password", "dob", "address")
        res = []
        for x in result:
            print({columnName[i]: x[i] for i, _ in enumerate(x)})
            res.append({columnName[i]: x[i] for i, _ in enumerate(x)})
        return res

    def find_by_login(self, loginid):
        sql = "select * from indutrading where loginid = (%s)"
        data = [loginid]
        cursor = connection.cursor()
        cursor.execute(sql, data)
        result = cursor.fetchall()
        columnName = ("id", "firstname", "lastname", "loginid", "password", "dob", "address")
        res = []
        for x in result:
            print({columnName[i]: x[i] for i, _ in enumerate(x)})
            res.append({columnName[i]: x[i] for i, _ in enumerate(x)})
        return res

    def search(self, params):
        fname = params.get("firstname", "")
        pageNo = params.get("pageNo", 0)
        pageSize = params.get("pageSize", 0)
        sql = "select * from indutrading where 1=1"
        if fname != "":
            sql += " and firstname like '" + fname + "%%' "
        if (pageSize > 0):
            pageNo = (pageNo - 1) * pageSize
            sql += " limit %s, %s"
        print('sql => ', sql)
        cursor = connection.cursor()
        cursor.execute(sql, [pageNo, pageSize])
        result = cursor.fetchall()
        columnName = ("id", "firstname", "lastname", "loginid", "password", "dob", "address")
        res = []
        for x in result:
            print({columnName[i]: x[i] for i, _ in enumerate(x)})
            res.append({columnName[i]: x[i] for i, _ in enumerate(x)})
        return res