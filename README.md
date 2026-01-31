# Pro Image Cropper Plus v2.1.0 – Fast, Precision Image Cropping Tool (Full Source Code)

Pro Image Cropper Plus v2.1.0 is a Python desktop application for **interactive image cropping with live preview, zoom, aspect ratios, and batch navigation**.  
This repository contains the full source code, allowing you to customize **crop logic, UI layout, zoom handling, batch processing, and aspect ratio tools** for personal, professional, or learning purposes.

------------------------------------------------------------
🌟 SCREENSHOT
------------------------------------------------------------

<img alt="Pro Image Cropper Plus Main Interface" src="https://github.com/rogers-cyber/ProImageCropperPlus/blob/main/ImageCropper%20-%20Main%20Interface.jpg" />

------------------------------------------------------------
🌟 FEATURES
------------------------------------------------------------

- 🖼 Multi-Format Image Support — Load JPG, JPEG, PNG, or GIF  
- 📂 Custom Output Selection — Choose exact save path and format  
- ✂️ Interactive Crop Rectangle — Drag and resize with handles  
- 🔍 Zoomable Canvas — Preview and adjust images at any scale  
- 📐 Adjustable Sliders — Control X, Y, Width, Height precisely  
- 🔄 Aspect Ratio Presets — 1:1, 16:9, 4:5, 9:16  
- ⚖ Constrain Proportions Mode — Maintain width/height ratio  
- ⏮ ⏭ Batch Image Navigation — Previous / Next images  
- ↩ ↪ Undo / Redo Crop History — Step back or forward through edits  
- 🖱 Keyboard Arrow Nudging — Fine-tune crop position  
- 🎨 Modern UI — Built with Tkinter + ttkbootstrap  
- ℹ Built-In About Panel — Feature overview and usage instructions  
- 🔒 Privacy First — Fully offline processing, no network required  

------------------------------------------------------------
🚀 INSTALLATION
------------------------------------------------------------

1. Clone or download this repository:


```
git clone https://github.com/rogers-cyber/ProImageCropperPlus.git
cd ProImageCropperPlus
```

2. Install required Python packages:

```
pip install Pillow ttkbootstrap
```

(Tkinter is included with standard Python installations.)

3. Run the application:

```
python ProImageCropperPlus.py
```

4. Optional: Build a standalone executable using PyInstaller:

```
pyinstaller --onefile --windowed ProImageCropperPlus.py
```

------------------------------------------------------------
💡 USAGE
------------------------------------------------------------

1. Open Images:
   - Click **Open Images** and select one or more images (JPG, PNG, GIF).  

2. Choose Output File:
   - Click **Save Cropped** to select save location and filename.  

3. Adjust Crop:
   - Drag the crop rectangle or use the sliders to adjust X, Y, Width, Height.  
   - Enable **Constrain Proportions** to maintain aspect ratio.  
   - Use **Aspect Buttons** to quickly apply common ratios.  

4. Zoom & Preview:
   - Adjust the **Zoom slider** for precise cropping.  
   - See real-time preview in the preview panel.  

5. Batch Navigation:
   - Use **Prev / Next** to navigate multiple images.  

6. Undo / Redo:
   - Click **Undo** or **Redo** to revert or reapply changes.  

7. Save Cropped Image:
   - Click **Save Cropped** to export the currently selected crop.  

8. Info / Help:
   - Click **About** for feature overview and tips.

------------------------------------------------------------
⚙️ CONFIGURATION OPTIONS
------------------------------------------------------------

Option                   | Description
------------------------ | --------------------------------------------------
Image Input              | Open JPG, JPEG, PNG, or GIF files
Output File              | Destination path and filename
X / Y / Width / Height   | Crop rectangle controls via sliders
Constrain Proportions    | Maintain width-to-height ratio
Aspect Presets           | Quick selection (1:1, 16:9, 4:5, 9:16)
Zoom Slider              | Adjust canvas zoom level
Crop Rectangle           | Drag and resize with handles
Undo / Redo              | Step backward or forward in crop history
Prev / Next              | Navigate batch images
Preview Panel            | Live cropped image preview
About / Info             | Built-in instructions and app details

------------------------------------------------------------
📦 OUTPUT
------------------------------------------------------------

- Cropped Image — Saved in chosen format (PNG, JPG, GIF)  
- Real-Time Preview — Updates as you adjust crop rectangle  
- Undo/Redo History — Tracks changes until the app is closed  

------------------------------------------------------------
📦 DEPENDENCIES
------------------------------------------------------------

- Python 3.10+  
- Pillow — Image loading and processing  
- Tkinter — Standard GUI framework  
- ttkbootstrap — Modern themed UI  
- pathlib, sys — Core application logic  

------------------------------------------------------------
📝 NOTES
------------------------------------------------------------

- Fully offline: no network connection required.  
- Crop rectangle can be dragged or resized from corners/edges.  
- Zoom scales the canvas while keeping the crop rectangle accurate.  
- Ideal for photographers, content creators, social media images, and batch cropping tasks.  
- Undo/Redo history supports multiple consecutive edits.

------------------------------------------------------------
👤 ABOUT
------------------------------------------------------------

Pro Image Cropper Plus v2.1.0 is maintained by **Mate Technologies**, providing a **fast, precise, and user-friendly offline image cropping solution**.

Website: https://matetools.gumroad.com

------------------------------------------------------------
📜 LICENSE
------------------------------------------------------------

Distributed as commercial source code.  
You may use it for personal or commercial projects.  
Redistribution, resale, or rebranding as a competing product is not allowed.

