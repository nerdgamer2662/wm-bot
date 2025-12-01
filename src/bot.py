import nextcord
from nextcord.ext import commands
from dotenv import dotenv_values

bot = commands.Bot()

config = dotenv_values(".env")

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.slash_command(description="My first slash command", guild_ids=[int(config.get("GUILD_ID"))])
async def hello(interaction: nextcord.Interaction):
    await interaction.send("Hello!")

bot.run(config.get("TOKEN"))