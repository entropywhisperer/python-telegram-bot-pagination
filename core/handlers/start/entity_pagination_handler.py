from telegram.ext import ContextTypes
from telegram.constants import ParseMode
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from core.config.global_config import settings, bot_flow
from core.config.entities_mock_db import mock_entities

async def handle_entity_pagination(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query

    await query.answer()

    # Extract page number
    page = int(query.data.split(":")[1])
    
    skip = page * settings.PAGINATION_PAGE_SIZE

    entities_paginated = mock_entities[skip:skip + settings.PAGINATION_PAGE_SIZE]

    # Check if next page exists
    has_next = len(mock_entities[skip:(skip + settings.PAGINATION_PAGE_SIZE + 1)]) > settings.PAGINATION_PAGE_SIZE
    has_prev = page > 0

    if not entities_paginated:
        await context.bot.send_message(
            chat_id=query.message.chat_id,
            text="No entities found"
        )
        return bot_flow.SELECTING_ENTITIES

    keyboard = build_entity_list_keyboard_paginated(
        entities=entities_paginated,
        page=page,
        has_next=has_next,
        has_prev=has_prev,
    )

    await query.edit_message_text(
        text="<b>Example text goes here</b>",
        reply_markup=keyboard,
        parse_mode=ParseMode.HTML,
    )

    return bot_flow.SELECTING_ENTITIES

def build_entity_list_keyboard_paginated(entities, page, has_next, has_prev):
    keyboard = []
    row = []

    # Entity buttons (2 per row)
    for entity in entities:
        row.append(
            InlineKeyboardButton(
                text=entity["entity_name"],
                callback_data=f"entity_select:{entity['entity_id']}"
            )
        )

        if len(row) == 2:
            keyboard.append(row)
            row = []

    if row:
        keyboard.append(row)

    # Pagination row
    nav_buttons = []

    if has_prev:
        nav_buttons.append(
            InlineKeyboardButton(
                "⬅️ Prev",
                callback_data=f"entity_page:{page - 1}"
            )
        )

    if has_next:
        nav_buttons.append(
            InlineKeyboardButton(
                "Next ➡️",
                callback_data=f"entity_page:{page + 1}"
            )
        )

    if nav_buttons:
        keyboard.append(nav_buttons)

    return InlineKeyboardMarkup(keyboard)