import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title('CORD-19 Explorer')
st.write('Interactive view of COVID-19 papers')

df = pd.read_csv('sample_data.csv')

min_year = int(df['year'].min())
max_year = int(df['year'].max())
year_range = st.slider('Select year range', min_year, max_year, (min_year, max_year))

journal_list = ['All'] + df['journal'].value_counts().head(10).index.tolist()
selected_journal = st.selectbox('Journal', journal_list)

filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
if selected_journal != 'All':
    filtered = filtered[filtered['journal'] == selected_journal]

st.write('Number of papers:', filtered.shape[0])

counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(counts.index.astype(str), counts.values)
ax.set_xlabel('Year')
ax.set_ylabel('Number of papers')
st.pyplot(fig)

st.table(filtered['journal'].value_counts().head(10))
st.dataframe(filtered[['title','authors','journal','year']].head(30))
