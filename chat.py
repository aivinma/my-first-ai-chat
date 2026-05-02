import os
import asyncio
from openai import AsyncOpenAI
from dotenv import load_dotenv

# 加载器
load_dotenv()

class AIChatBot:
    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=os.getenv("API_KEY"),
            base_url=os.getenv("BASE_URL")
        )
        self.history = [{"role": "system", "content": "你是一位资深的高分子材料研发工程师，擅长PI、CPI等材料的合成与性能分析。"}]
    async def get_response(self, user_input):
        self.history.append({"role": "user", "content": user_input})
        try:
            response = await self.client.chat.completions.create(
                model=os.getenv("MODEL_NAME"),
                messages=self.history,
                temperature=0.7
            )
            ai_reply = response.choices[0].message.content
            self.history.append({"role": "assistant", "content": ai_reply})
            return ai_reply
        except Exception as e:
            print(f"发生错误: {e}")
            return "对不起，我暂时无法回答这个问题。"

async def main():
    bot = AIChatBot()
    print("===欢迎使用 AI 助手（输入‘quit’ 或 ‘退出’ 退出对话）===")
    while True:
        user_input = input("\n你：")
        if user_input.lower() in ["quit", "退出"]:
            print("再见！对话已结束")
            break
        if not user_input.strip():
            continue
        response = await bot.get_response(user_input)
        print(f"\n AI：{response}")
    print("\n")

if __name__ == "__main__":
    asyncio.run(main())