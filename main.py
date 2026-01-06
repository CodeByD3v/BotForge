import discord
from discord.ext import commands

# Create intnents
intents  = discord.Intents.default()
intents.message_content = True

# Create bot with prefix 
bot = commands.Bot(
    command_prefix = "!",
    intents = intents
    )

# Prefix Command
@bot.command(name = "helloworld")
async def hello_world(ctx):
    await ctx.send("Hello , World!")


# Tree command
@bot.tree.command(name = "byeworld" , description="Say goodbye")
async def byeworld(interaction : discord.Interaction):
    await interaction.response.send_message("Bye world")

# Hybrid Command
@bot.hybrid_command(name = "greet")
async def greet(ctx):
    # await ctx.respond("Greetings!")
    await ctx.reply("Greetings!")
    # await ctx.send(ctx.author.mention +"Greetings!")
    # await ctx.reply(ctx.author.display_name + " Greetings!")
    # await ctx.send(ctx.author.display_name+ " Greetings!")
    # await ctx.send(ctx.author.global_name)
    # await ctx.send(ctx.author.id)
    # await ctx.send(ctx.guild.name)
    # await ctx.send(f"<@{ctx.author.id}> Greetings!")

@bot.hybrid_command(name = "sendtochannel")
async def send_to_channel(ctx):
        server_id = ctx.guild.id
        all_channels = await ctx.guild.fetch_channels()
        print(all_channels)
        for channel in all_channels:
            await ctx.send(f" - {channel.name}  , ID : {channel.id}")

# Text channels Command
@bot.hybrid_command(name = "textchannels")
async def send_to_channel(ctx):
    # server_id = ctx.guild.id
    text_channels = ctx.guild.text_channels
    for channel in text_channels:
        await ctx.send(f"- {channel.name} ID: {channel.id}")

# Combined channels by type filter
@bot.hybrid_command(name = "channelsbytype")
async def channelsbytype(ctx , type : str):
    if type.lower() == "all":
        mychannels = await ctx.guild.fetch_channels()
        for channel in mychannels:
            await ctx.send(f" - {channel.name}  , ID : {channel.id}")

    elif type.lower() == "text":
        text_channels  = ctx.guild.text_channels
        for channel in text_channels:
            await ctx.send(f" - {channel.name}  , ID : {channel.id}")
    
    elif type.lower() == "voice":
        voice_channels = ctx.guild.voice_channels
        for channel in text_channels:
            await ctx.send(f" - {channel.name}  , ID : {channel.id}")
    
    elif type.lower() == "category":
        category_channels = ctx.guild.categories
        for channel in category_channels:
            await ctx.send(f" - {channel.name}  , ID : {channel.id}")
    
    elif type.lower() == "stage":
        stage_channels = [ch for ch in ctx.guild.channels  if isinstance(ch , discord.StageChannel)]
        for channel in stage_channels: 
            await ctx.send(f"- {channel.name} ID:{channel.id}")

    else:
        await ctx.send("""Invalid channel type. Please use 'all' , 
                            'text' , 'voice','category' , or 'stage'.""")


#send a channel
@bot.hybrid_command(name = "channeloption")
async def channeloptions(ctx , channel_id : str):
    channel = ctx.guild.get_channel(int(channel_id))
    await channel.send("This is a message sent to the specified channel!")
    await ctx.interaction.response.send_message("The message is sent.")


@bot.hybrid_command(name="channeloptions")
async def channeloptions(ctx, channel: discord.TextChannel):
    await ctx.send("This is a message sent to the specified channel!" )
    # await ctx.interaction.response.send_message("The message is sent." , channel.name)


""" Task
create a command which will take channel and massage as input 
and send the message to the speicified channel.
but if channelis smae as the context channel , then send "not allowed" message
"""

@bot.hybrid_command(name="sendmsgtochannel")
async def channeloptions(ctx, channel: discord.TextChannel , message: str):
    
    if ctx.channel.id == channel.id:
        await ctx.interaction.response.send_message("you are in same channel")
        return 
    
    await channel.send(message)

    await ctx.interaction.response.send_message("The message is sent.")


""" Task

CREATE A COMMAND WHICH WILL 
SEND GUILD DATA LIKE NAME , ID , MEMEBER COUNT , OWNER NAME & ID 
TO THE CONTEXT CHANNEL

"""


"""Task
HYBRID_GROUP COMMAND
"""

@bot.hybrid_group(name = "channels")
async def channel_list(ctx):
    pass

@channel_list.command(name = "text")
async def text_channels(ctx):
    text_channels = ctx.guild.text_channels
    for channel in text_channels:
        await ctx.send(f"- {channel.name} (ID: {channel.id})")

@bot.event
async def on_ready():
    # await bot.load_extension("Cogs.mycommand")
    await bot.load_extension("Cogs.Api")
    await bot.load_extension("Cogs.Moderator")
    await bot.tree.sync()
    print(f'Logged in as {bot.user}')

# Run bot 
bot.run("ACCESS KEY")