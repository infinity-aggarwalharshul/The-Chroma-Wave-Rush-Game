import cv2
import numpy as np
from PIL import Image, ImageSequence
import os

def webp_to_mp4(webp_path, mp4_path, target_w, target_h, fps=30):
    if not os.path.exists(webp_path):
        print(f"Error: {webp_path} not found")
        return False
        
    print(f"Opening {webp_path}...")
    img = Image.open(webp_path)
    frames = []
    
    # Extract frames
    for i, frame in enumerate(ImageSequence.Iterator(img)):
        # Convert PIL to RGB
        frame_rgb = frame.convert('RGB')
        frames.append(frame_rgb)
    
    if not frames:
        print("No frames found")
        return False
        
    src_w, src_h = frames[0].size
    print(f"Source: {src_w}x{src_h} | Target: {target_w}x{target_h} | Frames: {len(frames)}")
    
    # Calculate scaling to fit
    ratio_w = target_w / src_w
    ratio_h = target_h / src_h
    scale = min(ratio_w, ratio_h)
    
    new_w = int(src_w * scale)
    new_h = int(src_h * scale)
    
    # Offsets to center
    off_x = (target_w - new_w) // 2
    off_y = (target_h - new_h) // 2
    
    # Setup VideoWriter
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video = cv2.VideoWriter(mp4_path, fourcc, fps, (target_w, target_h))
    
    if not video.isOpened():
        print("Failed to open VideoWriter")
        return False
    
    for frame_pil in frames:
        # Resize frame
        resized = frame_pil.resize((new_w, new_h), Image.Resampling.LANCZOS)
        
        # Create black background
        canvas = Image.new('RGB', (target_w, target_h), (5, 0, 17)) # Match theme BG
        canvas.paste(resized, (off_x, off_y))
        
        # Convert to BGR for OpenCV
        frame_bgr = cv2.cvtColor(np.array(canvas), cv2.COLOR_RGB2BGR)
        video.write(frame_bgr)
        
    video.release()
    print(f"Saved to {mp4_path}")
    return True

# Paths
brain_dir = r"C:\Users\Mi\.gemini\antigravity\brain\6b64676c-e6fb-4644-a4eb-8990bb65c301"
landscape_webp = os.path.join(brain_dir, "gameplay_preview_1768770166461.webp")
portrait_webp = os.path.join(brain_dir, "portrait_preview_video_retry_1768774021897.webp")

print("Starting Precision Conversion Process...")
webp_to_mp4(landscape_webp, "video_landscape.mp4", 1920, 1080)
webp_to_mp4(portrait_webp, "video_portrait.mp4", 800, 1200)
print("Done.")
