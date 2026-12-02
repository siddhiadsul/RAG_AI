import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib
import requests
from openai import OpenAI
from config import api_key

client = OpenAI(api_key=api_key)

def create_embedding(text_list):
    # https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "nomic-embed-text",
        "input": text_list
    })

    embedding = r.json()["embeddings"] 
    return embedding

def inference(prompt):
    print("Thinking...")
    r = requests.post("http://localhost:11434/api/generate", json={
        # "model": "deepseek-r1",
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
    })
    response = r.json()
    # print(response)
    return response

def inference_openai(prompt):
    print("Thinking...")
    response = client.responses.create(
        model="gpt-4o-mini",
        input = prompt
    )
    return response.output_text

df = joblib.load("embeddings.joblib")

incoming_query = input("Ask a Question: ")
question_embedding = create_embedding([incoming_query])[0]

#find similarity of question embedding with all the chunk embeddings
# print(np.vstack(df["embedding"].values))
# print(np.vstack(df["embedding"].values).shape)
similarities = cosine_similarity(np.vstack(df["embedding"]), [question_embedding]).flatten()
# print(similarities)
top_results = 5
max_index = similarities.argsort()[::-1][0:top_results]
# print(max_index)
new_df = df.iloc[max_index]
# print(new_df[["title", "number", "text"]])

prompt = f"""
You are an expert teaching assistant for the Sigma Web Development Course.

You are given video subtitle chunks in JSON format.

-----------------------------------
DATA:
{new_df[["title", "number", "start", "end", "text"]].to_json(orient="records", lines=True)}

-----------------------------------
USER QUESTION:
"{incoming_query}"

-----------------------------------

TASK:
- Identify the most relevant video and timestamp where the concept is taught.
- Explain the concept clearly like a teacher.

-----------------------------------

STRICT OUTPUT RULES (VERY IMPORTANT):

- Output ONLY the final answer.
- Do NOT show reasoning, steps, or analysis.
- Do NOT print JSON, chunks, or intermediate data.
- Do NOT write sentences like:
  "Let's find", "I identified", "Based on", etc.
- Do NOT add any headings like "Video Guidance".

- Your response MUST start EXACTLY with:
  Video Title:

- Follow this format EXACTLY:

Video Title: <title>  
Video Number: <number>  
Timestamp: <mm:ss - mm:ss>  

Explanation:  
<3–5 line clear explanation>

-----------------------------------

ADDITIONAL RULES:

- Merge timestamps if from same video.
- Convert seconds to mm:ss format.
- Choose ONLY the most relevant video.
- Do NOT hallucinate any data.
- Keep explanation simple and useful.

-----------------------------------

If the question is unrelated to the course content, reply EXACTLY:
"I can only answer questions related to the course content."
"""

with open("prompt.txt", "w", encoding="utf-8") as f:
    f.write(prompt)

result = inference(prompt)

response = result["response"]
print(response)

# response = inference_openai(prompt)
# print(response)

with open("response.txt", "w", encoding="utf-8") as f:
    f.write(response)
# for index, item in new_df.iterrows():
#     print(index, item["title"], item["number"], item["text"], item["start"], item["end"])