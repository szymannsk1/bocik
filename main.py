import discord
from discord import app_commands
import os
from dotenv import load_dotenv
import datetime

# Ładowanie tokena z .env (lokalnie) lub z zmiennych środowiskowych (Railway/Render)
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    print("❌ BŁĄD: Nie znaleziono DISCORD_TOKEN!")
    print("Dodaj token w zmiennych środowiskowych lub w pliku .env")
    exit(1)

class MyBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True  # potrzebne do niektórych funkcji
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def on_ready(self):
        print(f"✅ Bot zalogowany jako: {self.user} (ID: {self.user.id})")
        print(f"📅 Data uruchomienia: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("🚀 Bot jest online i gotowy do pracy!")

        # Synchronizacja komend slash (tylko przy starcie)
        try:
            synced = await self.tree.sync()
            print(f"✓ Zsynchronizowano {len(synced)} komend slash")
        except Exception as e:
            print(f"⚠️ Błąd synchronizacji komend: {e}")

    @app_commands.command(name="ping", description="Sprawdza opóźnienie bota")
    async def ping(self, interaction: discord.Interaction):
        latency = round(self.latency * 1000)
        embed = discord.Embed(
            title="🏓 Pong!",
            description=f"**Opóźnienie:** {latency}ms",
            color=discord.Color.green()
        )
        embed.set_footer(text=f"Bot działa od: {self.user.name}")
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="hello", description="Przywitaj się z botem")
    async def hello(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="👋 Cześć!",
            description=f"Witaj {interaction.user.mention}!\nJak mogę Ci dzisiaj pomóc?",
            color=discord.Color.blue()
        )
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="info", description="Informacje o bocie")
    async def info(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="🤖 Informacje o bocie",
            color=discord.Color.purple()
        )
        embed.add_field(name="Nazwa", value=self.user.name, inline=True)
        embed.add_field(name="ID", value=self.user.id, inline=True)
        embed.add_field(name="Opóźnienie", value=f"{round(self.latency * 1000)}ms", inline=True)
        embed.add_field(name="Serwery", value=len(self.guilds), inline=True)
        embed.set_thumbnail(url=self.user.avatar.url if self.user.avatar else None)
        embed.set_footer(text="Stworzony z ❤️ przez Ciebie")
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="say", description="Bot powtarza Twoją wiadomość")
    @app_commands.describe(tekst="Co mam powiedzieć?")
    async def say(self, interaction: discord.Interaction, tekst: str):
        await interaction.response.send_message(tekst)

bot = MyBot()
bot.run(TOKEN)
