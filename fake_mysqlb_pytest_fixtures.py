
print("Hello Fake-Mysql-Pytest-Fixtures")

class MySqlDB:
    def __init__(self):
        self.connection = Connection()
    def connect(self, connection_string):
        return self.connection

class Connection:
    def __init__(self):
        self.cur = Cursor()
    def cursor(self):
        return self.cur
    def close(self):
        pass

class Cursor:
    def execute_qry(self, query):
        if query == "select john":
            return 111
        elif query == "select tom":
            return 112
        else:
            return -1
    def close(self):
        pass