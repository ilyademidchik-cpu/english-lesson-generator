import streamlit as st
from openai import OpenAI

def generate_lesson_content(api_key, topic, level):
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    prompt = f"""Ты опытный методист. Создай план урока для {level} по теме "{topic}".
Верни ответ в формате Markdown.
Структура ответа:
1. 5 ключевых слов по теме с переводом на русский.
2. Идея для игры с детьми.
3. 3 вопроса для обсуждения.
"""

    try:
        completion = client.chat.completions.create(
            model="google/gemini-3-pro-preview",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
        )
        return completion.choices[0].message.content
        
    except Exception as e:
        return f"Error generating lesson: {str(e)}"

def main():
    st.title("👩‍🏫 English Teacher Assistant")
    st.write("Generate lesson materials quickly using AI!")

    # Sidebar for API Key
    st.sidebar.title("Configuration")
    api_key = st.sidebar.text_input("Enter OpenRouter API Key", type="password")
    st.sidebar.caption("Get your key at [openrouter.ai](https://openrouter.ai/)")

    with st.form("lesson_form"):
        topic = st.text_input("Lesson Topic (e.g., Fruits, Animals, Colors):", placeholder="Fruits")
        level = st.selectbox("Student Level:", ["Beginner", "Intermediate"])
        
        submitted = st.form_submit_button("Generate Lesson")

        if submitted:
            if not api_key:
                 st.error("Please enter OpenRouter API Key in the sidebar.")
            elif topic.strip() == "":
                st.error("Please enter a topic.")
            else:
                st.success(f"Generating lesson for topic: **{topic}** ({level})...")
                
                with st.spinner("AI is thinking..."):
                    result = generate_lesson_content(api_key, topic, level)
                
                st.markdown("---")
                st.markdown(result)

if __name__ == "__main__":
    main()
