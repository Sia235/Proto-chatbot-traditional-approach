import sys
import traceback

from aiohttp import web

from botbuilder.core import (
    BotFrameworkAdapter,
    BotFrameworkAdapterSettings
)

from botbuilder.schema import Activity

from bots.echo_bot import EchoBot


# Bot Settings
SETTINGS = BotFrameworkAdapterSettings(
    app_id="",
    app_password=""
)

# Create Adapter
ADAPTER = BotFrameworkAdapter(SETTINGS)

# Create Bot
BOT = EchoBot()


# Error Handler
async def on_error(context, error):

    print(error)

    traceback.print_exc()

    await context.send_activity(
        "The bot encountered an error."
    )


ADAPTER.on_turn_error = on_error


# Endpoint
async def messages(req):

    if "application/json" not in req.headers["Content-Type"]:

        return web.Response(
            status=415
        )

    body = await req.json()

    activity = Activity().deserialize(body)

    auth_header = (
        req.headers["Authorization"]
        if "Authorization" in req.headers
        else ""
    )

    response = await ADAPTER.process_activity(
        activity,
        auth_header,
        BOT.on_turn
    )

    if response:

        return web.json_response(
            data=response.body,
            status=response.status
        )

    return web.Response(status=201)


APP = web.Application()

APP.router.add_post(
    "/api/messages",
    messages
)


if __name__ == "__main__":

    try:

        web.run_app(
            APP,
            host="localhost",
            port=3978
        )

    except Exception as error:

        raise error