import os
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
IMAGE_PATH = BASE_DIR / "infernoththumbnail.png"
load_dotenv()  # reads .env from the project root / current directory
TOKEN = os.environ["DISCORD_TOKEN"]
GUILD = discord.Object(id=1585333036646531135)


intents = discord.Intents.default()
intents.message_content = True
# intents.message_content = True  # only if you read message text
# intents.members = True          # only if you need member events/cache

class Bot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # 1. Register everything in the guild scope (instant)
        self.tree.copy_global_to(guild=GUILD)
        await self.tree.sync(guild=GUILD)

        # 2. Remove the old global commands (they linger until cleared)
        self.tree.clear_commands(guild=None)
        await self.tree.sync()
        

    async def on_ready(self):
        await self.change_presence(status=discord.Status.online, activity=discord.Game(name="Infernoth SMP"))
        print(f"Logged in as {self.user} ({self.user.id})")
        print("Bot is ready.")

class EmbedSelector(discord.ui.View):
    @discord.ui.button(label="Main", style=discord.ButtonStyle.primary)
    async def about(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            title="Infernoth SMP",
            description="""
            **Infernoth SMP** is a multiplayer shop-survival server.\n
            Players can build, trade, and survive together in a shared world.
            Join us to experience the ultimate multiplayer survival adventure!
            """,
            color=discord.Color.red(),
        )
        embed.add_field(name="JAVA IP", value="play.infernoth.net", inline=False)
        embed.add_field(name="BEDROCK IP", value="bedrock.infernoth.net", inline=False)
        embed.add_field(name="PORT", value="25586", inline=False)
        embed.set_footer(text=" - Infernoth SMP Dev Team")
        embed.set_thumbnail(url="attachment://infernoththumbnail.png")
        await interaction.response.send_message(
            embed=embed,
            file=discord.File(IMAGE_PATH),
            ephemeral=False,
        )
    @discord.ui.button(label="Help", style=discord.ButtonStyle.primary)
    async def help(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            title="Help",
            description="This is the help embed.",
            color=discord.Color.red(),
        )
        embed.add_field(name="Commands", value="/ping, /aboutembed, /sendembed", inline=False)
        embed.set_thumbnail(url="attachment://infernoththumbnail.png")
        await interaction.response.send_message(
            file=discord.File(IMAGE_PATH),
            ephemeral=False,
            embed=embed
        )


bot = Bot()


@bot.tree.command(name="sendembed", description="Send an embed with selectable buttons")
async def sendembed(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Select an Embed",
        description="Choose an embed from the buttons below.",
        color=discord.Color.red(),
    )
    await interaction.response.send_message(embed=embed, view=EmbedSelector(), ephemeral=True)


@bot.tree.command(name="ping", description="Check that the bot is alive")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!", ephemeral=True)

bot.run(TOKEN)