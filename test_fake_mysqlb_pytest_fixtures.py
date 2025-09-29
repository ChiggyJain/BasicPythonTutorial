from fake_mysqlb_pytest_fixtures import MySqlDB
import pytest

@pytest.fixture(scope='module')
def cur():
    print("Setting up db connection")
    db = MySqlDB()
    conn = db.connect("server")
    curs = conn.cur
    yield curs
    curs.close()
    conn.close()
    print("closing up db connection")

def test_john(cur):
    johnId = cur.execute_qry("select john")
    assert johnId == 111