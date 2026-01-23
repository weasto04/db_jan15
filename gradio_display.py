import gradio as gr
import sqlite3
import pandas as pd

def fetch_playoffteams():
    conn = sqlite3.connect('fbplayoffs.db')
    cursor = conn.cursor()
    query = """
        SELECT *
        from fbplayoffs;
    """
    cursor.execute(query)
    records = cursor.fetchall()
    conn.close()
    records_df = pd.DataFrame(records, columns=['id', 'City', 'Name'])
    return records_df

iface = gr.Interface(fn = fetch_playoffteams, inputs = [], outputs = gr.Dataframe(headers=['id', 'City', 'Name']))
iface.launch()