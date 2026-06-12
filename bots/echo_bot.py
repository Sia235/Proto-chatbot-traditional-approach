from botbuilder.core import (
    ActivityHandler,
    TurnContext
)


class EchoBot(ActivityHandler):

    async def on_message_activity(
        self,
        turn_context: TurnContext
    ):

        text = (
            turn_context.activity.text
            .strip()
            .lower()
        )

        if text == "hello":

            response = (
                "Hello! Welcome."
            )

        elif text == "help":

            response = """
Capabilities

1. hello
2. help
3. reverse <text>
4. about
"""

        elif text.startswith("reverse"):

            message = (
                text.replace(
                    "reverse",
                    ""
                ).strip()
            )

            if message:

                response = (
                    message[::-1]
                )

            else:

                response = (
                    "Enter text after reverse."
                )

        elif text == "about":

            response = (
                "Traditional Chatbot using Microsoft Bot Framework"
            )

        else:

            response = (
                "Invalid input. Type HELP."
            )

        await turn_context.send_activity(
            response
        )