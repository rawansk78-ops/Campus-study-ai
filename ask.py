import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def main() -> None:
    notes = Path("data/courses.md").read_text(encoding="utf-8")
    client = OpenAI(
        api_key=os.environ["LLM_API_KEY"],
        base_url=os.environ.get("LLM_BASE_URL"),
    )
    model = os.environ.get("LLM_MODEL", "gemini-2.5-flash")
    question = input("Ask a study question: ").strip()
    if not question:
        print("No question entered.")
        return

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": f"Answer strictly from these notes. If missing, say 'Not in notes':\n\n{notes}",
            },
            {"role": "user", "content": question},
        ],
    )
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
