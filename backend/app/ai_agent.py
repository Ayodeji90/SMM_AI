from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv

load_dotenv()

class ContentGenerator:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key or api_key == "your_openai_api_key":
            print("Warning: OPENAI_API_KEY not found or invalid. Using mock mode.")
            self.llm = None
        else:
            self.llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=0.7,
                api_key=api_key
            )
        self.output_parser = StrOutputParser()

    def generate_post(self, topic: str, platform: str, tone: str) -> str:
        if self.llm is None:
            return f"[MOCK] Generated post about {topic} for {platform} in {tone} tone."
            
        if platform.lower() == "x":
            template = """
            You are a social media expert. Write a tweet about {topic}.
            The tone should be {tone}.
            Include relevant hashtags.
            Keep it under 280 characters.
            """
        elif platform.lower() == "linkedin":
            template = """
            You are a thought leader on LinkedIn. Write a post about {topic}.
            The tone should be {tone}.
            Structure it with a hook, body, and call to action.
            Include relevant hashtags.
            """
        else:
            template = """
            Write a social media post about {topic} for {platform}.
            Tone: {tone}.
            """

        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | self.llm | self.output_parser
        
        return chain.invoke({"topic": topic, "platform": platform, "tone": tone})

agent = ContentGenerator()
