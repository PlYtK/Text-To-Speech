import asyncio

from PyQt5.QtCore import QThread, pyqtSignal
from twitchio.ext import commands

from localization import t


# ===================================================================
# 5. TWITCH BOT И ФОНОВЫЙ ПОТОК
# ===================================================================
class TwitchBot(commands.Bot):
    def __init__(self, token, channel, loop, on_log, on_text, blacklist):
        super().__init__(token=token, prefix='!!!',
                         initial_channels=[channel], loop=loop)
        self.on_log = on_log
        self.on_text = on_text
        self.blacklist = blacklist

    async def event_ready(self):
        self.on_log(t('connected_as', nick=self.nick))

    async def event_message(self, message):
        if message.echo or not message.content:
            return
        if message.author.name.lower() in self.blacklist:
            return

        content = message.content
        text = None
        if content.startswith(('!tts ', '!ттс ')):
            text = content[5:]
        elif content.startswith('!'):
            text = content[1:]

        if text and text.strip():
            self.on_log(f'{message.author.name}: {text}')
            self.on_text(text)


class BotThread(QThread):
    log = pyqtSignal(str)
    stopped = pyqtSignal()

    def __init__(self, token, channel, tts, blacklist):
        super().__init__()
        self.token = token.replace('oauth:', '').strip()
        self.channel = channel.strip().lstrip('#')
        self.tts = tts
        self.blacklist = blacklist
        self.loop = None
        self.bot = None

    def run(self):
        self.loop = asyncio.new_event_loop()
        asyncio.set_event_loop(self.loop)
        try:
            self.bot = TwitchBot(self.token, self.channel, self.loop,
                                 self.log.emit, self.tts.speak, self.blacklist)
            self.loop.run_until_complete(self.bot.start())
        except Exception as e:
            self.log.emit(f'Error: {e}')
        finally:
            self.loop.close()
            self.stopped.emit()

    def stop(self):
        if self.bot and self.loop and self.loop.is_running():
            asyncio.run_coroutine_threadsafe(self.bot.close(), self.loop)
