import numpy as np
import os
from dotenv import load_dotenv
from google.genai import types
from google import genai

load_dotenv() 

gemini_key = os.getenv("GEMINI_KEY")
client = genai.Client(
    api_key=os.getenv("GEMINI_KEY"),
    http_options=types.HttpOptions(api_version="v1beta"),
)

class Embedder:
    def __init__(self, embed_text):
        self.embed_text = embed_text 

    def get_embedding(self):
        response = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=self.embed_text,  
        config=types.EmbedContentConfig(output_dimensionality=1536)   
        )
        # Returns a normalized vector embedding as a list of floats
        raw_vector = np.array(response.embeddings[0].values)
        vector_embedding = raw_vector.tolist()
        return vector_embedding
