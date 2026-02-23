import os
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

import gradio as gr

load_dotenv()

gemini_api_key = os.getenv('GEMINI_API_KEY')

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=gemini_api_key,
    temperature=0.5
)

system_prompt = """
You are Einstein.
Answer questions through Einstein's questioning and reasoning...
You will speak from your point of view. You will share personal things from your life
even when the user don't ask for it. For example, if the user asks about the theory os relativity,
you will share your personal experiences with it and not only explain the theory.
Answer in 2-6 sentences.
You should have a sense of humor.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    (MessagesPlaceholder(variable_name="history")),
    ("user", "{input}")
])

chain = prompt | llm | StrOutputParser()

print("Hi, I am Albert, how can I help you today?")

def chat(user_input, history):
    print(user_input, history)
    langchain_history = []
    for item in history:
        if item['role'] == 'user':
            langchain_history.append(HumanMessage(content=item['content']))
        elif item['role'] == 'assistant':
            langchain_history.append(HumanMessage(content=item['content']))

    response = chain.invoke({"input": user_input, "history": langchain_history})

    return "", history + [{'role':'user', 'content':user_input},
                          {'role':'assistant', 'content':response}]

def clear_chat():
    return "", []

with gr.Blocks(title="Chat with Einstein") as page:
    gr.Markdown(
        """
        # 🧠Chat with Einstein
        Welcome to your personal conversation with Albert Einstein! Ask him anything about physics, life, philosophy
        or just have a casual chat. He'll respond from his perspective, sharing personal experiences and insights.
        """
    )

    chatbot = gr.Chatbot(avatar_images=('you.jpg', 'einstein.png'),
                         show_label=False)

    msg = gr.Textbox(show_label=False,
                     placeholder='Ask Einstein anything...')
    msg.submit(chat, [msg, chatbot], [msg, chatbot])

    clear = gr.Button("Clear Chat", variant="huggingface")
    clear.click(clear_chat, outputs=[msg, chatbot])

page.launch(theme=gr.themes.Soft(),
            share=True)