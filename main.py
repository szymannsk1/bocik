import discord
from discord import app_commands
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    print("❌ BŁĄD: Nie znaleziono DISCORD_TOKEN!")
    exit(1)

class MyBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def on_ready(self):
        print(f"✅ Bot zalogowany jako: {self.user}")
        print("🚀 Bot jest online!")

        try:
            synced = await self.tree.sync()
            print(f"✓ Zsynchronizowano {len(synced)} komend slash")
        except Exception as e:
            print(f"⚠️ Błąd synchronizacji: {e}")

    @app_commands.command(name="ping", description="Sprawdza opóźnienie bota")
    async def ping(self, interaction: discord.Interaction):
        latency = round(self.latency * 1000)
        await interaction.response.send_message(f"🏓 Pong! Opóźnienie: **{latency}ms**")

    @app_commands.command(name="hello", description="Przywitaj się z botem")
    async def hello(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"👋 Cześć {interaction.user.mention}!")

    @app_commands.command(name="info", description="Informacje o bocie")
    async def info(self, interaction: discord.Interaction):
        embed = discord.Embed(title="🤖 Informacje o bocie", color=discord.Color.purple())
        embed.add_field(name="Nazwa", value=self.user.name, inline=True)
        embed.add_field(name="Serwery", value=len(self.guilds), inline=True)
        embed.add_field(name="Opóźnienie", value=f"{round(self.latency * 1000)}ms", inline=True)
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="say", description="Bot powtarza tekst")
    @app_commands.describe(tekst="Co mam powiedzieć?")
    async def say(self, interaction: discord.Interaction, tekst: str):
        await interaction.response.send_message(tekst)

bot = MyBot()
bot.run(TOKEN)
