from agent.agent import Agent

agent = Agent()

print("=== AI Agent ===")
print("Type 'exit' to quit")

while True:

    user_query = input("\nYou: ")

    if user_query.lower() == "exit":
        break

    response = agent.run(user_query)

    print("\nAssistant:", response)