# Natural language to SQL

The notebook seeds a sample SQLite database, embeds schema descriptions in FAISS, prompts an OpenAI model with retrieved context, and attempts to execute the generated SQL.

Open `natural_language_sql.ipynb` in Colab or Jupyter with `faiss-cpu`, `langchain`, `langchain-community` and `openai` versions compatible with the notebook's legacy imports. Set `OPENAI_API_KEY` in the kernel environment. OpenAI requests require network access and may incur charges. Use the generated sample database because model-generated SQL is executed directly. Load only the FAISS index created locally by this notebook because the loader permits pickle deserialization.
