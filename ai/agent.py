from ai.llm import call_llm
from ai.prompts import SYSTEM_PROMPT
from ai.memory import Memory

class AIAgent:
    def __init__(self):
        self.memory = Memory()

    def run(self, user_input):
        self.memory.add("user", user_input)

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            *self.memory.get()
        ]

        reply = call_llm(messages)

        self.memory.add("assistant", reply)
        return reply
