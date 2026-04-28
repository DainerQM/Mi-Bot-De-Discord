import discord
from discord.ext import commands
import os
import random
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

TOKEN = 'Tu_token'

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

@bot.command()
async def saludar(ctx):
    await ctx.send(f'¡Hola {ctx.author.name}! \n ¿Cómo estás?')

@bot.command()
async def meme(ctx):
    img = os.listdir('img')
    img_random = random.choice(img)

    with open(f'img/{img_random}', 'rb') as f:
        imagen = discord.File(f)
    await ctx.send(file=imagen)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url 
            await attachment.save(f"./img/{attachment.filename}") 
            await ctx.send(get_class(model_path="./keras_model.h5", labels_path='./labels.txt', img_path=f"./{attachment.filename}")) 
        else: 
            await ctx.send("Olvidaste subir la imagen :(")

bot.run(TOKEN)
