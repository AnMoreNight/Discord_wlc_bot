import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get bot token from environment variable
TOKEN = os.getenv('DISCORD_BOT_TOKEN')

# Set up intents (required for member events)
intents = discord.Intents.default()
intents.members = True  # Required to receive member join events
intents.message_content = True  # Required if bot needs to read messages

# Create bot instance
bot = commands.Bot(command_prefix='!', intents=intents)


@bot.event
async def on_ready():
    """Called when the bot is ready and connected to Discord"""
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} server(s)')


def get_introduction_channel(guild):
    """Find the introduction channel in the guild"""
    # Option 1: Try to get channel ID from environment variable
    intro_channel_id = os.getenv('INTRODUCTION_CHANNEL_ID')
    if intro_channel_id:
        try:
            channel = guild.get_channel(int(intro_channel_id))
            if channel:
                return channel
        except ValueError:
            pass
    
    # Option 2: Search for channel by common names
    common_names = ['introduction', 'introductions', 'intro', 'welcome', 'new-members']
    for name in common_names:
        channel = discord.utils.get(guild.text_channels, name=name)
        if channel:
            return channel
    
    return None


@bot.event
async def on_member_join(member):
    """Called when a member joins a server"""
    try:
        # Get the introduction channel
        intro_channel = get_introduction_channel(member.guild)
        
        # Create a welcome message
        welcome_text = (
            f"Welcome to **{member.guild.name}**, {member.mention}! 🎉\n\n"
            f"We're excited to have you here! Please take a moment to read the server rules "
            f"and introduce yourself in the introduction channel.\n\n"
            f"Enjoy your stay!"
        )
        
        # Create an embed for better formatting and cross-platform compatibility
        embed = discord.Embed(
            title=f"Welcome to {member.guild.name}! 🎉",
            description=welcome_text,
            color=discord.Color.green()
        )
        
        # Add introduction channel link if found
        if intro_channel:
            intro_link = f"https://discord.com/channels/{member.guild.id}/{intro_channel.id}"
            embed.add_field(
                name="📝 Introduction Channel",
                value=f"[Click here to go to #{intro_channel.name}]({intro_link})",
                inline=False
            )
        
        # Send a direct message to the new member
        await member.send(embed=embed)
        print(f"Sent welcome DM to {member.name} ({member.id})")
        
    except discord.Forbidden:
        # User has DMs disabled or blocked the bot
        print(f"Could not send DM to {member.name} ({member.id}) - DMs may be disabled")
    except Exception as e:
        print(f"Error sending welcome message to {member.name}: {e}")


# Run the bot
if __name__ == "__main__":
    if not TOKEN:
        print("Error: DISCORD_BOT_TOKEN not found in environment variables!")
        print("Please create a .env file with your bot token.")
    else:
        bot.run(TOKEN)

