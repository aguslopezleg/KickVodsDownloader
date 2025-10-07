from kickapi import KickAPI
import ffmpeg
import re
# Create an instance of KickAPI
kick_api = KickAPI()

def clean_filename(name):
    """
    Cleans the filename by removing invalid characters.
    """
    # Replace invalid characters with underscores
    clean_name = re.sub(r'[<>:"/\\|?*]', '_', name)
    # Limit the length of the name
    return clean_name[:200]

def format_duration(milliseconds):
    """
    Converts milliseconds to HH:MM:SS format
    """
    total_seconds = milliseconds // 1000
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

def get_vods(username):
    """
    Gets the VODs from a channel and displays a list of available VODs to download.
    """
    i = 0
    channel = kick_api.channel(username)
    print(f"\n🎬 Showing VODs from {username} 🎬")
    print("📋 Select the VOD you want to download:")
    print("─" * 50)

    for video in channel.videos[:5]:
        print(f"  {i} - {video.title} ⏱️ {format_duration(video.duration)}")
        i += 1
        
    print("─" * 50)
    selection = int(input("🎯 Select the VOD you want to download: "))
    print("─" * 50)

    print("📺 Select the quality of the VOD you want to download:")
    print("  1 - 1080p 🔥")
    print("  2 - 720p  ⭐")
    print("  3 - 480p  ✨")
    print("  4 - 360p  💫")
    print("  5 - 160p  📱")

    quality = int(input("🎨 Select the VOD quality you want to download: "))

    # Dictionary to map quality option to corresponding string
    qualities = {
        1: "1080p60",
        2: "720p60",
        3: "480p30",
        4: "360p30",
        5: "160p30"
    }
    
    # Get the selected video
    selected_video = channel.videos[selection]
    stream_url_base = selected_video.stream

    # Replace 'master.m3u8' with the selected quality and 'playlist.m3u8'
    if "hls/master.m3u8" in stream_url_base and quality in qualities:
        stream_url = stream_url_base.replace("hls/master.m3u8", f"hls/{qualities[quality]}/playlist.m3u8")
    else:
        print("⚠️ Could not build the URL for the selected quality, using the original.")
        stream_url = stream_url_base

    print("─" * 50)

    # Return the stream URL, video title, and quality
    return stream_url, selected_video.title, qualities[quality]
    
def download_vod(stream_url, title, quality):
    """
    Downloads a VOD using ffmpeg, copying the stream directly to an mp4 file.
    The filename includes the stream title and quality.
    """
    # Create filename with the title and quality
    clean_name = clean_filename(title)
    output = f"{clean_name}_{quality}.mp4"
    
    print(f"\n⬇️  Downloading: {title}")
    print(f"📁 Output file: {output}")
    print("🔄 Downloading... Please wait...\n")
    
    try:
        (
            ffmpeg
            .input(stream_url)
            .output(output, c='copy')
            .run(overwrite_output=True)
        )
        print(f"\n✅ Download completed successfully!")
        print(f"📂 File saved: {output}")
    except Exception as e:
        print(f"\n❌ Error downloading VOD: {e}")

def main():
    print("\n" + "=" * 50)
    print("🎮 KICK VODs DOWNLOADER 🎮")
    print("=" * 50)
    
    username = input("\n👤 Enter the Kick channel name: ").strip()
    
    if not username:
        print("❌ Channel name cannot be empty")
        return
    
    stream_url, title, quality = get_vods(username)
    download_vod(stream_url, title, quality)

if __name__ == "__main__":
    main()
    
