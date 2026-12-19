```python
`import`` asyncio
``import`` os
``import`` sys
``from`` telethon ``import`` TelegramClient
``from`` telethon``.``errors ``import`` ``(``
    RPCError``,``
    UsernameInvalidError``,``
    UsernameNotOccupiedError``,``
``)``
``from`` telethon``.``tl ``import`` functions
``from`` telethon``.``tl``.``types ``import`` User


``def`` load_api_credentials``()`` ``->`` ``tuple``[``int``,`` ``str``]:``
    api_id_raw ``=`` os``.``getenv``(``"API_ID"``)``
    api_hash ``=`` os``.``getenv``(``"API_HASH"``)``
    ``if`` ``not`` api_id_raw ``or`` ``not`` api_hash``:``
        ``raise`` RuntimeError``(``
            ``"Please set both API_ID and API_HASH environment variables."``
        ``)``
    ``return`` ``int``(``api_id_raw``),`` api_hash


``async`` ``def`` get_profile``(``client``:`` TelegramClient``,`` username``:`` ``str``)`` ``->`` ``dict``:``
    clean_username ``=`` username``.``strip``().``lstrip``(``"@"``)``
    entity ``=`` ``await`` client``.``get_entity``(``clean_username``)``

    ``if`` ``not`` ``isinstance``(``entity``,`` User``):``
        ``raise`` ValueError``(``
            ``f"@``{``clean_username``}`` resolved to ``{``type``(``entity``).``__name__``}``, not a user account."``
        ``)``

    full ``=`` ``await`` client``(``functions``.``users``.``GetFullUserRequest``(``entity``))``

    ``return`` ``{``
        ``"id"``:`` entity``.``id``,``
        ``"username"``:`` entity``.``username``,``
        ``"first_name"``:`` entity``.``first_name``,``
        ``"last_name"``:`` entity``.``last_name``,``
        ``"about"``:`` full``.``full_user``.``about``,``
        ``"is_bot"``:`` entity``.``bot``,``
        ``"is_verified"``:`` entity``.``verified``,``
        ``"is_premium"``:`` entity``.``premium``,``
    ``}``


``async`` ``def`` main``()`` ``->`` ``None``:``
    ``if`` ``len``(``sys``.``argv``)`` ``<`` ``2``:``
        ``print``(``"Usage: python profile.py @username"``)``
        sys``.``exit``(``1``)``

    api_id``,`` api_hash ``=`` load_api_credentials``()``
    client ``=`` TelegramClient``(``"me"``,`` api_id``,`` api_hash``)``

    ``async`` ``with`` client``:``
        ``try``:``
            profile ``=`` ``await`` get_profile``(``client``,`` sys``.``argv``[``1``])``
        ``except`` ``(``
            UsernameNotOccupiedError``,``
            UsernameInvalidError``,``
            ValueError``,``
        ``)`` ``as`` exc``:``
            ``print``(``f"Lookup error: ``{``exc``}``"``,`` ``file``=``sys``.``stderr``)``
            sys``.``exit``(``1``)``
        ``except`` RPCError ``as`` exc``:``
            ``print``(``f"Telegram API error: ``{``exc``}``"``,`` ``file``=``sys``.``stderr``)``
            sys``.``exit``(``1``)``

    ``print``(``"Profile information:"``)``
    ``for`` key``,`` value ``in`` profile``.``items``():``
        ``print``(``f"  ``{``key``}``: ``{``value``}``"``)``


``if`` __name__ ``==`` ``"__main__"``:``
    asyncio``.``run``(``main``())`
```
