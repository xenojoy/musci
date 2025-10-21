import discord
from discord.ext import commands
import asyncio
import yt_dlp

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

ytdl_format_options = {
    'format': 'bestaudio/best',
    'noplaylist': True,
    'quiet': True,
}
ffmpeg_options = {'options': '-vn'}
ytdl = yt_dlp.YoutubeDL(ytdl_format_options)

@bot.command()
async def play(ctx, *, url):
    """Play a song from YouTube"""
    if not ctx.author.voice:
        return await ctx.send("🎧 প্রথমে voice channel এ join করো!")
    channel = ctx.author.voice.channel
    if not ctx.voice_client:
        await channel.connect()
    vc = ctx.voice_client
    loop = asyncio.get_event_loop()
    data = await loop.run_in_executor(None, lambda: ytdl.extract_info(url, download=False))
    song_url = data['url']
    title = data.get('title', 'Unknown Title')
    vc.stop()
    vc.play(discord.FFmpegPCMAudio(song_url, **ffmpeg_options))
    await ctx.send(f"🎶 এখন বাজছে: **{title}**")

@bot.command()
async def stop(ctx):
    if ctx.voice_client:
        ctx.voice_client.stop()
        await ctx.send("⏹️ গান বন্ধ করা হয়েছে।")

@bot.command()
async def leave(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("👋 আমি voice channel থেকে বেরিয়ে গেলাম।")

bot.run("YOUR_BOT_TOKEN")
