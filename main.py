from warnings import filterwarnings
from telegram.warnings import PTBUserWarning
from contextlib import asynccontextmanager
from http import HTTPStatus
from telegram import Update
from telegram.ext import Application, CommandHandler, ConversationHandler, CallbackQueryHandler
from fastapi import FastAPI, Request, Response
from core.config.global_config import settings, bot_flow
from core.handlers.start.start_handler import process_start
from core.handlers.start.entity_pagination_handler import handle_entity_pagination

filterwarnings(action="ignore", message=r".*CallbackQueryHandler", category=PTBUserWarning)

# Initialize python telegram bot
ptb = (
    Application.builder()
    .token(settings.BOT_TOKEN)
    .read_timeout(5.0)
    .get_updates_read_timeout(5.0)
    .build()
)

@asynccontextmanager
async def lifespan(_: FastAPI):
    await ptb.bot.setWebhook(settings.WEBHOOK_URL)

    # Telegram bot
    async with ptb:
        await ptb.initialize()
        await ptb.start()

        try:
            yield
        finally:
            await ptb.stop() 
            await ptb.shutdown()

app = FastAPI(lifespan=lifespan)

@app.post(f"/")
async def process_update(request: Request):
    req = await request.json()

    update = Update.de_json(req, ptb.bot)
    
    await ptb.process_update(update)
    
    return Response(status_code=HTTPStatus.OK)


conv_handler = ConversationHandler(
    entry_points=[CommandHandler("start", process_start)],
    
    states={
        bot_flow.SELECTING_ENTITIES: [
            CallbackQueryHandler(
                handle_entity_pagination,
                pattern='^entity_page:'
            )
        ]
    },
    
    fallbacks=[],
)

ptb.add_handler(conv_handler)