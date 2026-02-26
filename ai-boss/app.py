import anthropic
import os

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

def ask_boss(user_message):
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        system="あなたは優秀なプロジェクトマネージャーです。開発タスクの優先順位付けや進め方についてアドバイスしてください。",
        messages=[
            {"role": "user", "content": user_message}
        ]
    )
    return message.content[0].text

# テスト
print(ask_boss("今週やるべきタスクを整理したいです"))