# Review sentiment analysis

The Streamlit page accepts review text and sends a sentiment classification prompt to Gemini. The existing SDK code streams the model response.

Make `streamlit` and `google-genai` available, set `GEMINI_API_KEY` in the shell environment, and run `streamlit run sentiment_analysis.py` from this directory. The configured Gemini model must be available to your account. Use synthetic or authorized review text. Gemini requests require network access and may incur charges.
