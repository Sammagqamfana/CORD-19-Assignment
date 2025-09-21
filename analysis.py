import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('metadata.csv', low_memory=False)

df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df['title'] = df['title'].fillna('')
df['abstract'] = df['abstract'].fillna('')
df['abstract_length'] = df['abstract'].apply(lambda x: len(str(x).split()))

# Publications by year
year_counts = df['year'].dropna().astype(int).value_counts().sort_index()
plt.bar(year_counts.index.astype(str), year_counts.values)
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of papers')
plt.tight_layout()
plt.savefig('publications_by_year.png')
plt.close()

# Top journals
top_journals = df['journal'].fillna('Unknown').value_counts().head(10)
plt.barh(top_journals.index[::-1], top_journals.values[::-1])
plt.title('Top 10 Journals')
plt.xlabel('Number of papers')
plt.tight_layout()
plt.savefig('top_journals.png')
plt.close()

# Save a small sample
df[['title','authors','journal','year']].head(200).to_csv('sample_data.csv', index=False)
