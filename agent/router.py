class Router:

    def route(self, query):

        query = query.lower()

        math_keywords = [
            "+",
            "-",
            "*",
            "/",
            "add",
            "subtract",
            "multiply",
            "divide"
        ]

        for keyword in math_keywords:
            if keyword in query:
                return "calculator"

        return "chat"