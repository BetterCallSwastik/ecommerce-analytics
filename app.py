from pathlib import Path
import sqlite3
import pandas as pd
import streamlit as st
st.set_page_config(page_title='Commerce Intelligence',page_icon='📊',layout='wide')
st.title('Commerce Intelligence | SQL Analytics')
st.caption('Synthetic retail data · 2025 · SQLite-powered business intelligence')
path=Path(__file__).with_name('ecommerce.db')
if not path.exists():
    st.error('Run python build.py first.');st.stop()
with sqlite3.connect(path) as con:
    categories=['All']+[r[0] for r in con.execute('SELECT DISTINCT category FROM products ORDER BY category')]
    category=st.sidebar.selectbox('Product category',categories)
    where='' if category=='All' else ' WHERE category=?'
    params=() if category=='All' else (category,)
    def read(sql): return pd.read_sql_query(sql,con,params=params)
    k=read('SELECT SUM(revenue) revenue,COUNT(DISTINCT order_id) orders,COUNT(DISTINCT customer_id) customers FROM sales'+where).iloc[0]
    a,b,c=st.columns(3);a.metric('Revenue',f'₹{k.revenue:,.0f}');b.metric('Completed orders',int(k.orders));c.metric('Active customers',int(k.customers))
    st.subheader('Monthly revenue');st.line_chart(read('SELECT substr(order_date,1,7) month,SUM(revenue) revenue FROM sales'+where+' GROUP BY 1 ORDER BY 1').set_index('month'))
    a,b=st.columns(2)
    with a:
        st.subheader('Category performance');st.bar_chart(read('SELECT category,SUM(revenue) revenue FROM sales'+where+' GROUP BY 1').set_index('category'))
    with b:
        st.subheader('Top products');st.dataframe(read('SELECT product,SUM(quantity) units,SUM(revenue) revenue FROM sales'+where+' GROUP BY 1 ORDER BY revenue DESC LIMIT 10'),hide_index=True)
    st.subheader('SQL query explorer')
    queries=[q.strip() for q in Path(__file__).with_name('queries.sql').read_text().split(';') if q.strip()]
    q=st.selectbox('Choose an analysis',queries,format_func=lambda x:x.splitlines()[0].removeprefix('-- '))
    st.caption('Query explorer uses the full dataset, independent of the category filter.')
    st.code(q,language='sql');st.dataframe(pd.read_sql_query(q,con),hide_index=True)
