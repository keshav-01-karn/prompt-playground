import os
import gradio as gr
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def compare_prompts(prompt1, prompt2):
    try:

        response1 = client.models.generate_content(
            model="gemini-3.1-flash-lite-preview",
            contents=prompt1
        )

        response2 = client.models.generate_content(
            model="gemini-3.1-flash-lite-preview",
            contents=prompt2
        )

        return response1.text, response2.text

    except Exception as e:
        return f"Error: {str(e)}", ""


iface = gr.Interface(
    fn=compare_prompts,
    inputs=[
        gr.Textbox(label="Prompt A", lines=4),
        gr.Textbox(label="Prompt B", lines=4)
    ],
    outputs=[
        gr.Textbox(label="Response A", lines=8),
        gr.Textbox(label="Response B", lines=8)
    ],
    title="Prompt Playground : Compare Prompt Variations",
    description="Enter two prompts and compare how the AI responds."
)

iface.launch(share=True)