#!/usr/bin/env python3
"""
Generate raster images (PNG) from design specs.
Requires: pip install Pillow
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Create assets/images directory if needed
os.makedirs("assets/images", exist_ok=True)

# Color palette
ACCENT = "#0e5a8a"
ACCENT_2 = "#083a5c"
BRAND = "#d4a373"
BG_LIGHT = "#f6fbff"
WHITE = "#ffffff"
MUTED = "#667085"

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

# Generate logo@1x (280x64)
def gen_logo_1x():
    size = (280, 64)
    img = Image.new("RGBA", size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # Icon box
    icon_box = (0, 0, 64, 64)
    draw.rectangle(icon_box, fill=hex_to_rgb(ACCENT), outline=hex_to_rgb(ACCENT))
    
    # MCC text in icon
    try:
        font = ImageFont.truetype("arial.ttf", 26)
    except:
        font = ImageFont.load_default()
    
    draw.text((12, 20), "MCC", fill=hex_to_rgb(WHITE), font=font)
    
    # Text
    try:
        title_font = ImageFont.truetype("arial.ttf", 14)
        sub_font = ImageFont.truetype("arial.ttf", 10)
    except:
        title_font = ImageFont.load_default()
        sub_font = ImageFont.load_default()
    
    draw.text((84, 16), "Mount Carmel College", fill=hex_to_rgb(ACCENT_2), font=title_font)
    draw.text((84, 36), "Land Acquisition Services", fill=hex_to_rgb(MUTED), font=sub_font)
    
    img.save("assets/images/logo@1x.png")
    print("✓ Generated assets/images/logo@1x.png")

# Generate logo@2x (560x128)
def gen_logo_2x():
    size = (560, 128)
    img = Image.new("RGBA", size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # Icon box (scaled 2x)
    icon_box = (0, 0, 128, 128)
    draw.rectangle(icon_box, fill=hex_to_rgb(ACCENT), outline=hex_to_rgb(ACCENT))
    
    # MCC text in icon
    try:
        font = ImageFont.truetype("arial.ttf", 52)
    except:
        font = ImageFont.load_default()
    
    draw.text((24, 40), "MCC", fill=hex_to_rgb(WHITE), font=font)
    
    # Text
    try:
        title_font = ImageFont.truetype("arial.ttf", 28)
        sub_font = ImageFont.truetype("arial.ttf", 20)
    except:
        title_font = ImageFont.load_default()
        sub_font = ImageFont.load_default()
    
    draw.text((168, 32), "Mount Carmel College", fill=hex_to_rgb(ACCENT_2), font=title_font)
    draw.text((168, 72), "Land Acquisition Services", fill=hex_to_rgb(MUTED), font=sub_font)
    
    img.save("assets/images/logo@2x.png")
    print("✓ Generated assets/images/logo@2x.png")

# Generate hero.png (1200x280)
def gen_hero():
    size = (1200, 280)
    img = Image.new("RGB", size, hex_to_rgb(WHITE))
    draw = ImageDraw.Draw(img)
    
    # Gradient-like background (simple)
    for y in range(size[1]):
        ratio = y / size[1]
        r = int(255 * (1 - ratio * 0.02))
        g = int(251 * (1 - ratio * 0.01))
        b = int(255 * (1 - ratio * 0.01))
        draw.line([(0, y), (size[0], y)], fill=(r, g, b))
    
    # Decorative box
    draw.rectangle((40, 40, 400, 240), fill=hex_to_rgb(WHITE), outline=hex_to_rgb("#e6f0fb"), width=2)
    
    # Circle accent
    circle_center = (360, 80)
    circle_radius = 36
    draw.ellipse(
        [circle_center[0] - circle_radius, circle_center[1] - circle_radius,
         circle_center[0] + circle_radius, circle_center[1] + circle_radius],
        fill=hex_to_rgb(ACCENT),
        outline=None
    )
    
    # Text
    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except:
        font = ImageFont.load_default()
    
    draw.text((56, 80), "Proposal", fill=hex_to_rgb(ACCENT), font=font)
    draw.text((56, 108), "Land acquisition planning & valuation", fill=hex_to_rgb(ACCENT), font=font)
    
    img.save("assets/images/hero.png")
    print("✓ Generated assets/images/hero.png")

if __name__ == "__main__":
    try:
        gen_logo_1x()
        gen_logo_2x()
        gen_hero()
        print("\nAll images generated successfully!")
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you have Pillow installed: pip install Pillow")
