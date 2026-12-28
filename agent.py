import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["AVALAI_API_KEY"],
    base_url="https://api.avalai.ir/v1",
)
MODEL = "gpt-4o-mini-2024-07-18"


def read(path):
    with open(path, encoding="utf-8-sig") as f:
        return f.read()


def build_messages(job, resume):
    """Build the first messages: instructions + job description + resume."""
    system = read("prompt.txt") + "\n\nJob description:\n" + job + "\n\nResume:\n" + resume
    return [{"role": "system", "content": system},
            {"role": "user", "content": "Hi, please start the interview."}]


def ask(messages):
    """Send the whole conversation to the model and return its answer."""
    response = client.chat.completions.create(
        model=MODEL, messages=messages, temperature=0, max_tokens=250)
    answer = response.choices[0].message.content
    messages.append({"role": "assistant", "content": answer})
    return answer


if __name__ == "__main__":
    messages = build_messages(read("job.txt"), read("resume.txt"))
    while True:
        print("\nInterviewer:", ask(messages))
        user = input("\nYou (type 'exit' to quit): ")
        if user.strip().lower() == "exit":
            break
        messages.append({"role": "user", "content": user})