#to run sql queries
# Read data	pd.read_sql(SELECT…) | Modify data	cursor.execute(DML)

import sqlite3
import pandas as pd

def run_select(q, conn):
    return pd.read_sql(q, conn)
    

def run_dml(q, conn):
    cursor = conn.cursor()
    cursor.execute(q)
    conn.commit()


conn = sqlite3.connect("store.db")

query = """select * from queries;"""

query_asin = """select * from queries where asin not like 'B000%'"""

delete_asin = """delete from queries where asin in (select asin from queries where asin not like 'B000%')"""

re1_select = """select * from queries where reviewerName = ' ' or reviewerName is NULL"""

delete_re1 = """delete from queries where reviewerName = ' ' or reviewerName is NULL"""

re2_select = """select * from queries where reviewerID not glob '[A-Za-z]*'"""

review_summary_select = """select * from queries where reviewText = ' ' 
                           OR reviewText is NULL
                           OR summary = ' '
                           OR summary is null"""

delete_review_summary = """delete from queries where reviewText = ' ' 
                           OR reviewText is NULL
                           OR summary = ' '
                           OR summary is null"""

delete_overall = """delete from queries where overall is NULL or overall = ' '"""

# unixreviewtime and reviewtime is all clear
#nothing much to clear 

df = run_select(query, conn)
print(df)




