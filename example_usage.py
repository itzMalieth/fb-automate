from fb_poster import create_facebook_post
import os

def test_posting():
    description = """Test post created by Selenium automation script. This post is meant to verify that the posting functionality works correctly, including handling multiline text and image attachments. If you see this post, it means the automation is working! #testing #automation #selenium"""
    image_path = "images\\69ee16c87ed4dr8pAQEDQvx1777211080.jpg"
    if not os.path.exists(image_path):
        print(f"Warning: {image_path} not found.")
        image_path = None
    print("--- Facebook Post Testing ---")
    success = create_facebook_post(
        description=description,
        image_path=image_path,
        headless=False
    )
    if success:
        print("✅ Testing completed successfully. Post was created.")
    else:
        print("❌ Testing failed. Post was not created.")
if __name__ == "__main__":
    test_posting()
