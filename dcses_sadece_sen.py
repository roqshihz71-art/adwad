import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix=".", intents=intents)

OWNER_ID = 592538925449478167

@bot.event
async def on_ready():
    activity = discord.Streaming(
        name="Sunucu Patlatma Yayını",
        url="https://www.twitch.tv/discord"
    )

    await bot.change_presence(
        status=discord.Status.online,
        activity=activity
    )

    print(f"{bot.user} olarak giriş yapıldı! Bot yayın yapıyor.")

@bot.command(name="voice")
async def join_voice(ctx, channel: discord.VoiceChannel=None):
    if ctx.author.id != OWNER_ID:
        return
    if channel is None:
        await ctx.send("Lütfen bir ses kanalını etiketle! Örnek: `.voice #genel-ses`")
        return
    if ctx.voice_client:
        if ctx.voice_client.channel == channel:
            await ctx.send(f"Zaten **{channel.name}** kanalındayım!")
        else:
            await ctx.voice_client.move_to(channel)
            await ctx.send(f"**{channel.name}** kanalına taşındım!")
    else:
        await channel.connect()
        await ctx.send(f"**{channel.name}** kanalına katıldım!")

@bot.command(name="leave")
async def leave_voice(ctx):
    if ctx.author.id != OWNER_ID:
        return
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("Ses kanalından ayrıldım. Görüşürüz!")
    else:
        await ctx.send("Zaten hiçbir ses kanalında değilim.")
@bot.command(name="2242")
async def spam_2242(ctx):
    basarili=0
    if ctx.author.id != OWNER_ID:
        return

    await ctx.send("discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone discord.gg/2242 @everyone")

bot.run("MTUyNTYwOTg5ODMzODAyNTU2Mg.GNduMw.nmjRd_WIov5U9umld1vd5xxkTpjUreQiQcvCDM")
