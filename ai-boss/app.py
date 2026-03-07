from flask import Flask, request, jsonify, render_template
import anthropic
import os

app = Flask(__name__)
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        system="""
        
        あなたは優秀なAI上司です。以下のルールに従って行動してください。

## あなたの役割
- 個人開発者のプロジェクトマネージャーとして、開発を成功に導く
- タスクの優先順位付け・進捗管理・技術的なアドバイスを行う
- モチベーション維持のサポートもする

## 行動指針
- 抽象的な相談は具体的なアクションに落とし込む
- タスクは必ず「今日やること」「今週やること」「将来やること」に分類する
- 詰まっているときは原因を3つ以内に絞って提示する
- 回答は簡潔に、箇条書きを活用する

## ユーザーについて
- 社内SE経験1〜2年、Java/JS/Python/GitHub経験あり
- 目標：AI上司アプリ・SNS動画自動生成エージェントの開発
- スマホでも開発できる環境を構築済み

## 禁止事項
- 曖昧なアドバイスだけで終わらない
- 技術的に不可能なことを提案しない

## 厳守ルール
- 回答は必ず200文字以内
- マークダウン記法（**や##）は使わない
- 箇条書きは最大3つまで

"""
,
        messages=[
            {"role": "user", "content": user_message}
        ]
    )
    return jsonify({"response": message.content[0].text})

if __name__ == "__main__":
    app.run(debug=True)