import discord
from discord.ext import commands

# Prefijo del bot
intents = discord.Intents.default()
intents.message_content = True

# Prefijo de los comandos
bot = commands.Bot(command_prefix='!', intents=intents)

# Comandos del bot
@bot.command(name = 'saludar')
async def saludar(ctx):
    await ctx.send('Hola, mon ami')

@bot.command(name = 'despedir')
async def saludar(ctx):
    await ctx.send('Adios, mon ami')
    
@bot.command(name = 'discord')
async def saludar(ctx):
    await ctx.send('Estas leyendo esto en Discord')

@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)


    

bot.run("")
