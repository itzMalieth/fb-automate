import os
from pathlib import Path
from dotenv import load_dotenv
from fbAuto import fbAutoFirefox

def create_facebook_post(description, image_path=None, headless=True):
    """
    Creates a Facebook post on the user's profile.
    
    Args:
        description (str): The text content of the post.
        image_path (str, optional): Path to the image file to attach.
        headless (bool): Whether to run the browser in headless mode. Defaults to True.
        
    Returns:
        bool: True if successful, False otherwise.
    """
    load_dotenv(override=True)
    
    cookies_file = os.getenv("COOKIES_FILE")
    if not cookies_file:
        print("Error: COOKIES_FILE is not set in the environment (.env)")
        return False

    fb_auto = fbAutoFirefox(headless=headless)
    try:
        print("Logging in...")
        fb_auto.login(cookies_file)
        
        print(f"Creating post: {description[:30]}...")
        success = fb_auto.postToProfile(description, image_path=image_path)
        
        if success:
            print("Post submitted successfully!")
        else:
            print("Failed to submit post.")
            
        return success
    except Exception as e:
        print(f"An error occurred: {e}")
        return False
    finally:
        fb_auto.close()

if __name__ == "__main__":
    # Example usage when running the script directly
    import sys
    if len(sys.argv) < 2:
        print("Usage: python fb_poster.py 'Your description' [path_to_image]")
    else:
        text = sys.argv[1]
        img = sys.argv[2] if len(sys.argv) > 2 else None
        create_facebook_post(text, image_path=img, headless=False)
