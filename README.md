# Facebook Auto Poster (Selenium)

A robust tool for automating Facebook profile posts using Selenium and Firefox. It supports text descriptions, image attachments, and automatic cleanup of unwanted default attachments.

## Features

*   **Cookie-Based Login**: Avoids repeated login credentials by using stored session cookies.
*   **Media Support**: Seamlessly attach images to your posts.
*   **Smart Cleanup**: Automatically removes Facebook's auto-generated link previews or default logo attachments.
*   **Success Verification**: Confirms the post was actually published by monitoring the UI state.
*   **Modular Design**: Can be easily imported as a Python module into other projects.

## Installation

1.  Ensure Python is installed on your system.
2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Download and include [GeckoDriver](https://github.com/mozilla/geckodriver/releases) (for Firefox) in your system PATH.

## Usage

### 1. Capture Session Cookies
First, you need to save your login session:
```bash
python get_session.py
```
A browser window will open. Login to Facebook manually. After 100 seconds, the session will be saved to `facebook_cookies.pkl`.

### 2. Environment Configuration
Create or update your `.env` file with the following:
```env
COOKIES_FILE=facebook_cookies.pkl
POST_TEXT="Your default post text"
IMAGE_PATH="images/default_image.jpg"
```

### 3. Create a Post via CLI
To create a post immediately from the terminal:
```bash
python create_post.py "Your post description here" --image "path/to/image.jpg"
```

### 4. Use as a Python Module
```python
from fb_poster import create_facebook_post

create_facebook_post(
    description="Hello from my automated script!",
    image_path="path/to/photo.jpg",
    headless=False
)
```

## Project Structure

*   `fbAuto.py`: The core class handling Facebook automation logic.
*   `script.js`: Injected JavaScript helpers for advanced DOM manipulation.
*   `fb_poster.py`: A simplified wrapper module for easy integration.
*   `get_session.py`: Utility to capture and save login cookies.
*   `example_usage.py`: A sample script demonstrating how to use the module.

---
**Disclaimer:** This tool is for educational purposes only. Ensure you comply with Facebook's Terms of Service and Community Standards when using automation.
