import discord
from google import genai
from dotenv import load_dotenv
import os
from discord.ext import commands

load_dotenv()

token = os.getenv("token")
gemini = os.getenv("gemini")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')


@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')


@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)


@bot.command(aliases=["?"])
async def ia(ctx, *, pregunta):
    client = genai.Client(api_key="TU_API_KEY_AQUI")

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=pregunta
    )

    await ctx.send(interaction.output_text)

  
bot.run(token)
