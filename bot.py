import os
import discord

TOKEN = os.environ["TOKEN"]

intents = discord.Intents.default()
intents.voice_states = True
intents.members = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print("Bot online")

@client.event
async def on_voice_state_update(member, before, after):
    if member.bot:
        return

    if before.channel is None and after.channel is not None:
        if not member.guild.voice_client:
            vc = await after.channel.connect()
            vc.play(discord.FFmpegPCMAudio("song.mp3"))

    if before.channel and member.guild.voice_client:
        if len(before.channel.members) == 1:
            await member.guild.voice_client.disconnect()

client.run(TOKEN)
