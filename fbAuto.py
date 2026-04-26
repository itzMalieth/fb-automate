import pickle, time, traceback
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

class fbAutoFirefox:
    def __init__(self, headless=True):
        self.logged_in = False
        options = Options()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--start-maximized")
        prefs = {
            "dom.webnotifications.enabled": False,
            "extensions.enabledScopes": 0,
            "font.language.group": "unicode",
            "intl.accept_languages": "si-LK,si,en-US,en",
        }
        profile = webdriver.FirefoxProfile()
        for key, value in prefs.items():
            profile.set_preference(key, value)
        options.profile = profile
        self.base_dir = Path(__file__).resolve().parent
        self.options = options
        self.driver = None
        with open(self.base_dir / "script.js", "r", encoding="utf-8") as f:
            self.script = f.read()

    def login(self, cookies_file):
        self.driver = webdriver.Firefox(options=self.options)
        with open(cookies_file, "rb") as f:
            cookies = pickle.load(f)
        self.driver.get("https://facebook.com")
        for cookie in cookies:
            self.driver.add_cookie(cookie)
        self.logged_in = True

    def functionWaiter(self, func_name, argstr='', max_tries=10):
        for _ in range(max_tries):
            if self.driver.execute_script(f"return window.{func_name}({argstr});"):
                return True
            time.sleep(2)
        return False

    def typeText(self, element, text):
        def is_emoji(c):
            return c in ('\U0001F600', '\U0001F64F') or '\U0001F300' <= c <= '\U0001F5FF' or '\U0001F680' <= c <= '\U0001F6FF' or '\U0001F700' <= c <= '\U0001F77F' or '\U0001F780' <= c <= '\U0001F7FF' or '\U0001F800' <= c <= '\U0001F8FF' or '\U0001F900' <= c <= '\U0001F9FF' or '\U0001FA00' <= c <= '\U0001FA6F' or '\U0001FA70' <= c <= '\U0001FAFF'
        def send_emoji(emoji):
            try:
                # Try direct send first, which often works in modern browsers
                element.send_keys(emoji)
                return
            except:
                pass

            try:
                emoji_icon = self.driver.execute_script('x=findAll("i",{"aria-label":"Emoji"});return x[x.length-1];')
                if emoji_icon:
                    emoji_icon.click()
                    time.sleep(1)
                    try:
                        flags_tab = self.driver.execute_script('x=findAll("div",{"aria-label":"Flags"});return x[x.length-1];')
                        if flags_tab:
                            flags_tab.click()
                            time.sleep(1)
                        
                        target_emoji = self.driver.execute_script('x=findAll("img",{alt:"'+emoji+'"});return x[x.length-1];')
                        if target_emoji:
                            target_emoji.click()
                    except:
                        pass
                    
                    # Try to focus back to the editor
                    editor = self.driver.execute_script('x=findAll("div",{"aria-label":"Write something..."});return x[x.length-1];')
                    if editor:
                        editor.click()
                else:
                    # If picker icon not found, last resort is already tried above (send_keys)
                    pass
            except Exception as e:
                print(f"Warning: Could not send emoji {emoji} via picker: {e}")
        for char in text.replace('\r', ''):
            if is_emoji(char):
                send_emoji(char)
            else:
                element.send_keys(char)

    def sharePost(self, post_link, group, share_text):
        status = False
        self.driver.get(post_link)
        self.driver.execute_script(self.script)
        self.functionWaiter('clickShareBtn')
        self.functionWaiter('clickGroupBtn')
        self.functionWaiter('focusSearch')
        self.typeText(self.driver.switch_to.active_element, group['name'])
        time.sleep(2)
        if self.functionWaiter('selectGroup', f"'{group['link']}'"):
            time.sleep(2)
            self.typeText(self.driver.switch_to.active_element, share_text)
            time.sleep(1)
            # Try clicking "Next" if it exists
            self.functionWaiter('clickNextBtn', max_tries=3)
            time.sleep(1)
            self.functionWaiter('clickPostBtn')
            time.sleep(2)
            status = True
        return status

    def shareToList(self, jobs, auth):
        if not self.logged_in:
            self.login(auth)
        for job in jobs:
            for group in job['group_list']:
                try:
                    self.sharePost(job['post_link'], group, job['share_text'])
                except Exception as e:
                    with open(self.base_dir / "error.txt", "a", encoding="utf-8") as f:
                        f.write(f"Error: {traceback.format_exc()}\n")

    def postToProfile(self, post_text, image_path=None):
        if not self.logged_in:
            raise RuntimeError("Login is required before posting to profile")
        self.driver.get("https://www.facebook.com/me")
        self.driver.execute_script(self.script)
        if not self.functionWaiter('clickCreatePost'):
            return False
        time.sleep(5) # Wait for post creation window to fully load

        # Clear any default/pre-attached media (like logo)
        self.driver.execute_script("window.removePostAttachment();")
        time.sleep(2)

        if image_path:
            # Click Add Photo button
            if self.functionWaiter('clickAddPhotoBtn'):
                time.sleep(2)
                # Find the file input and send the image path
                file_input = self.driver.execute_script("return window.findFileInput();")
                if file_input:
                    file_input.send_keys(str(Path(image_path).resolve()))
                    time.sleep(3) # Wait for image to upload

        if not self.functionWaiter('focusPostEditor'):
            return False
        self.typeText(self.driver.switch_to.active_element, post_text)
        time.sleep(2)

        if image_path:
            # If we uploaded an image, we definitely want to remove any auto-generated link previews
            self.driver.execute_script("window.removeLinkPreview();")
            time.sleep(1)

        # Try clicking "Next" if it exists (some FB layouts require this before "Post")
        self.functionWaiter('clickNextBtn', max_tries=3)
        time.sleep(2)
        if not self.functionWaiter('clickSubmitPost'):
            return False
        
        # Verify if the post window actually closed (confirming success)
        # We wait up to 15-20 seconds for FB to finish processing
        if self.functionWaiter('isPostWindowClosed', max_tries=10):
            print("Post window closed. Success confirmed.")
            time.sleep(2)
            return True
        else:
            print("Post window still visible. Might have failed or taking too long.")
            return False

    def close(self):
        if self.driver:
            self.driver.quit()
