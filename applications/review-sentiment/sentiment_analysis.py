# input: question|review ->
# output: positive, negative and neutral [one of them]

# text -> llm [prompt[text+instruction]] -> output
# !pip install streamlit
# web application - a user can give any review -> llm [prompt[text+instruction]] -> output
## GEMINI GOOGLE
## text -> model deployed on thier cloud -> output
## text -> via an api - gemini -> results
import base64
import os
from google import genai
from google.genai import types
import streamlit as st
st.title("Sentiment Analysis")
txt = st.text_area("enter the review for sentiment analysis")
print(txt)
# Prompt: systemmessage +  human messsage + aimessage
#systemmessage - setting up a task specific instruction
# human message - ca change - review
# aimessage: output from the llm
# SystemMessage = "Classify the given text in to positive, negative and neutral sentiment."
SystemMessage = "write a python code for the given user question"

def generate():
    client = genai.Client(
        api_key=os.environ["GEMINI_API_KEY"],
    )
    model = "gemini-2.0-flash-lite"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=str(SystemMessage) + str(txt)),
            ],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        response_mime_type="text/plain",
    )
    print("content stream:", client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ))
    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        print(chunk.text, end="")
    return(chunk.text)
out_txt = generate()
st.write(out_txt)