from agent.llm import LLM
from agent.memory import Memory
from agent.router import Router
from tools.calculator import Calculator
from tools.tools import TOOLS

class Agent:

    def __init__(self):
        self.llm = LLM()
        self.memory = Memory()
        self.calculator = Calculator()
        self.router = Router()

    def run(self, user_query):

        # Ask the router where to send the query
        decision = self.decide_tool(user_query)

        # Calculator flow
        if "calculator" in decision.lower():

            expression = (
            user_query.lower()
            .replace("what is", "")
            .replace("calculate", "")
            .replace("?", "")
            .strip()
        )
            print(f"Expression: {expression}")

            try:
                result = eval(expression)
                return f"The answer is {result}"

            except Exception:
                return "Sorry, I could not calculate that."

        # Chat flow
        self.memory.add_message("user", user_query)

        messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            }
        ]

        # Add conversation history
        messages.extend(self.memory.get_messages())

        # Get response from LLM
        response = self.llm.generate(messages)

        # Store assistant response in memory
        self.memory.add_message(
            "assistant",
            response
        )

        return response
    
    def decide_tool(self, user_query):
        messages = [
        {
            "role": "system",
            "content": TOOLS
        },
        {
            "role": "user",
            "content": user_query
        }
    ]
        
        response = self.llm.generate(messages)

        print("\nRaw LLM Decision:", response)


        return response.strip()