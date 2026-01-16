from telegram import Update
from telegram.ext._contexttypes import ContextTypes
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from core.config.global_config import settings, bot_flow
from core.config.entities_mock_db import mock_entities

async def process_start(update: Update, _: ContextTypes.DEFAULT_TYPE) -> None:
    entities = mock_entities[:settings.PAGINATION_PAGE_SIZE]

    entities_paginated = mock_entities[:settings.PAGINATION_PAGE_SIZE + 1]

    has_next = len(entities_paginated) > settings.PAGINATION_PAGE_SIZE

    await update.message.reply_text(
        text="<b>Example text goes here</b>",
        reply_markup=build_entity_list_keyboard(entities, has_next),
        parse_mode=ParseMode.HTML
    )

    return bot_flow.SELECTING_ENTITIES

def build_entity_list_keyboard(entities, has_next: bool):
    keyboard = []
    row = []

    for entity in entities:
        row.append(
            InlineKeyboardButton(
                text=entity["entity_name"],
                callback_data=f"entity_select:{entity['entity_id']}"
            )
        )

        # Once we have 2 buttons, push the row
        if len(row) == settings.BUTTONS_PER_ROW:
            keyboard.append(row)
            row = []

    # Append remaining button (odd count)
    if row:
        keyboard.append(row)

    # Pagination row
    if has_next:
        keyboard.append([
            InlineKeyboardButton(
                text="Next ➡️",
                callback_data="entity_page:1"
            )
        ])

    return InlineKeyboardMarkup(keyboard)
