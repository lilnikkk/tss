import discord
from discord.ext import commands
import gtts
import os
import asyncio
# Thiết lập bot với prefix mặc định là '/'
bot = commands.Bot(command_prefix='/', intents=discord.Intents.all())
# Ngôn ngữ mặc định (vi cho Vietnamese)
default_lang = 'vi'
# Danh sách ngôn ngữ hỗ trợ từ gTTS (có thể mở rộng)
supported_langs = {
    'af': 'Afrikaans', 'ar': 'Arabic', 'bg': 'Bulgarian', 'bn': 'Bengali', 'bs': 'Bosnian',
    'ca': 'Catalan', 'cs': 'Czech', 'cy': 'Welsh', 'da': 'Danish', 'de': 'German',
    'el': 'Greek', 'en': 'English', 'eo': 'Esperanto', 'es': 'Spanish', 'et': 'Estonian',
    'fi': 'Finnish', 'fr': 'French', 'gu': 'Gujarati', 'hi': 'Hindi', 'hr': 'Croatian',
    'hu': 'Hungarian', 'hy': 'Armenian', 'id': 'Indonesian', 'is': 'Icelandic', 'it': 'Italian',
    'ja': 'Japanese', 'jw': 'Javanese', 'km': 'Khmer', 'kn': 'Kannada', 'ko': 'Korean',
    'la': 'Latin', 'lv': 'Latvian', 'mk': 'Macedonian', 'ml': 'Malayalam', 'mr': 'Marathi',
    'my': 'Myanmar', 'ne': 'Nepali', 'nl': 'Dutch', 'no': 'Norwegian', 'pl': 'Polish',
    'pt': 'Portuguese', 'ro': 'Romanian', 'ru': 'Russian', 'si': 'Sinhala', 'sk': 'Slovak',
    'sq': 'Albanian', 'sr': 'Serbian', 'su': 'Sundanese', 'sv': 'Swedish', 'sw': 'Swahili',
    'ta': 'Tamil', 'te': 'Telugu', 'th': 'Thai', 'tl': 'Filipino', 'tr': 'Turkish',
    'uk': 'Ukrainian', 'ur': 'Urdu', 'vi': 'Vietnamese', 'zh-cn': 'Chinese (Simplified)',
    'zh-tw': 'Chinese (Traditional)'
}
@bot.event
async def on_ready():
    print(f'Bot {bot.user} đã sẵn sàng!')
@bot.command()
async def say(ctx, *, text: str):
    """Lệnh chính: /say <text> - Bot sẽ nói text trong voice chat bạn đang tham gia."""
    if not ctx.author.voice:
        await ctx.send("Bạn phải tham gia một kênh thoại trước!")
        return
    
    voice_channel = ctx.author.voice.channel
    vc = await voice_channel.connect()
