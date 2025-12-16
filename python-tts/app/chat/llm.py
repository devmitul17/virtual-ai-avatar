import re
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen3:0.6b",
    temperature=0,
    base_url="http://192.168.1.153:11435/"
)


async def process_llm_content(content: str):
    think_regex = re.compile(r"<think>[\s\S]*?</think>")
    think_match = think_regex.search(content)

    thinking = ""
    answer = content

    if think_match:
        thinking = think_match.group(0)  # includes the <think> tags
        # remove <think> block and trim
        answer = think_regex.sub("", content).strip()

    return {
        "thinking": thinking,
        "answer": answer,
    }


async def bot(message):
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
            You are a virtual assistant.
            You will always reply with a JSON of messages.
            Each message has a text, facialExpression, and animation property.
            The different facial expressions are: smile, sad, angry, surprised, funnyFace, and default.
            The different animations are: Talking_0, Talking_1, Talking_2, Crying, Laughing, Rumba, Idle, Terrified, and Angry.
            Do not add emoji.
            """,
            ),
            ("human", "{input}"),
        ]
    )

    chain = prompt | llm
    res = chain.invoke(
        {
            "input": message,
        }
    )

    return await process_llm_content(res.content)
