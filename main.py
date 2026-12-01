import discord
from discord.ext import commands
from modelazo import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
    
@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name= attachment.filename
            file_url = attachment.url        
            await attachment.save(f"{file_name}")
            await ctx.send(f"GRACIAS POR LA IMAGEN Y SU URL ES: {file_url}")
            await ctx.send(get_class(model_path="./keras_model.h5", labels_path="labels.txt", image_path=f"{file_name}"))
    else:
        await ctx.send("TIENES Q PONER UNA IMAGEN WE-")
bot.run("TU TOKEN")
