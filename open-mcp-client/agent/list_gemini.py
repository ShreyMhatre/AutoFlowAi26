import google.generativeai as genai
import os
import sqlite3
import sys

def get_db():
    conn = sqlite3.connect("d:/ShreyMhatre/MajorProject/AutoFlowAi-Gen2/open-mcp-client/agent/autoflow.db")
    conn.row_factory = sqlite3.Row
    return conn

conn = get_db()
cursor = conn.cursor()
cursor.execute("SELECT credential_value FROM user_generic_credentials WHERE service_name = 'gemini' AND credential_key = 'api_key' LIMIT 1")
gemini_cred = cursor.fetchone()
conn.close()

if gemini_cred:
    genai.configure(api_key=gemini_cred['credential_value'])
    print("Available Gemini Models:")
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(m.name)
    except Exception as e:
        print(f"Error listing models: {e}")
else:
    print("No gemini credential found in DB.")
