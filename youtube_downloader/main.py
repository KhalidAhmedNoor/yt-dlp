import yt_dlp
import os

def download_video(url, output_path='youtube_downloader/downloads'):
    """
    Downloads a video or audio from YouTube using yt-dlp.
    """
    try:
        if not os.path.exists(output_path):
            os.makedirs(output_path)

        ydl_opts = {
            'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
            'listformats': True,
            'quiet': True,
            'no_warnings': True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(url, download=False)
            formats = info_dict.get('formats', [])

            print(f"Title: {info_dict.get('title')}")
            print("\nSelect an option:")

            video_formats = [f for f in formats if f.get('vcodec') != 'none' and f.get('acodec') != 'none' and f.get('ext') == 'mp4']
            audio_formats = [f for f in formats if f.get('vcodec') == 'none' and f.get('acodec') != 'none']

            for i, f in enumerate(video_formats):
                print(f"{i+1}. Video - {f.get('format_note', 'N/A')} ({f.get('ext')})")

            audio_option_start_num = len(video_formats) + 1
            for i, f in enumerate(audio_formats):
                 print(f"{audio_option_start_num + i}. Audio only - {f.get('format_note', 'N/A')} ({f.get('ext')})")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                return

            selected_format = None
            if 1 <= choice <= len(video_formats):
                selected_format = video_formats[choice - 1]
                print(f"You selected: Video - {selected_format.get('format_note', 'N/A')}")
            elif choice >= audio_option_start_num:
                audio_choice = choice - audio_option_start_num
                if 0 <= audio_choice < len(audio_formats):
                    selected_format = audio_formats[audio_choice]
                    print(f"You selected: Audio only - {selected_format.get('format_note', 'N/A')}")

            if selected_format:
                ydl_opts['format'] = selected_format['format_id']
                ydl_opts['listformats'] = False
                ydl_opts['quiet'] = False
                with yt_dlp.YoutubeDL(ydl_opts) as ydl_download:
                    print(f"\nDownloading...")
                    ydl_download.download([url])
                    print("Download completed successfully!")
                    print(f"File saved in: {os.path.abspath(output_path)}")
            else:
                print("Invalid choice.")

    except yt_dlp.utils.DownloadError:
        print("\nError: Invalid YouTube URL or video is unavailable.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    video_url = input("Enter the YouTube video URL: ")
    download_video(video_url)