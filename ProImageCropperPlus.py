import sys
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import ttkbootstrap as tb

# =================== APP CONFIG ===================
APP_NAME = "Pro Image Cropper Plus"
APP_VERSION = "2.1.0"
APP_AUTHOR = "Mate Technologies"
APP_WEBSITE = "https://matetools.gumroad.com"

def resource_path(name):
    base = getattr(sys, "_MEIPASS", Path(__file__).parent)
    return Path(base) / name

# ================= APP =================

app = tk.Tk()

style_obj = tb.Style(theme="superhero")

app.title(f"{APP_NAME} {APP_VERSION}")
app.geometry("1200x680")

app.update_idletasks()

try:
    app.iconbitmap(str(resource_path("logo.ico")))
except Exception as e:
    print("Icon error:", e)

# =================== VARIABLES ===================
image_paths = []
current_index = 0
img = None
tk_img = None
rect_id = None
handles = {}
active_handle = None
drag_data = {"x":0,"y":0,"item":None}
HANDLE_SIZE = 10
history = []
redo_stack = []

# Crop variables
crop_x = tk.IntVar(master=app, value=0)
crop_y = tk.IntVar(master=app, value=0)
crop_width = tk.IntVar(master=app, value=100)
crop_height = tk.IntVar(master=app, value=100)
constrain_aspect = tk.BooleanVar(master=app, value=False)
aspect_ratio_value = tk.DoubleVar(master=app, value=1.0)
crop_status = tk.StringVar(master=app, value="Idle")
crop_output_path = tk.StringVar(master=app, value="")

# Zoom variable
zoom_scale = tk.DoubleVar(master=app, value=1.0)

# =================== FUNCTIONS ===================

def select_images():
    global image_paths, current_index
    paths = filedialog.askopenfilenames(filetypes=[("Images","*.jpg *.jpeg *.png *.gif")])
    if paths:
        image_paths = list(paths)
        current_index = 0
        load_image(image_paths[current_index])

def select_crop_output():
    path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[
            ("PNG","*.png"),
            ("JPEG","*.jpg"),
            ("GIF","*.gif")
        ]
    )
    if path:
        crop_output_path.set(path)
        crop_image()   # auto-save after choosing

def load_image(path):
    global img, tk_img
    img = Image.open(path)
    update_canvas_image()
    reset_crop()
    update_sliders()
    update_preview()
    update_status(f"Loaded: {path}")

def update_canvas_image():
    global tk_img
    if img is None: return
    # Apply zoom
    w, h = int(img.width*zoom_scale.get()), int(img.height*zoom_scale.get())
    tk_img = ImageTk.PhotoImage(img.resize((w,h), Image.Resampling.LANCZOS), master=app)
    canvas.config(scrollregion=(0,0,w,h))
    canvas.delete("all")
    canvas.create_image(0,0,anchor="nw",image=tk_img)
    draw_rectangle()

def reset_crop():
    if img is None: return
    crop_x.set(0)
    crop_y.set(0)
    crop_width.set(img.width)
    crop_height.set(img.height)
    aspect_ratio_value.set(crop_width.get()/max(1,crop_height.get()))
    history.clear()
    redo_stack.clear()

def draw_rectangle():
    global rect_id, handles
    if img is None: return
    canvas.delete("rect")
    for h in handles.values():
        canvas.delete(h)
    handles.clear()

    x, y, w, hgt = crop_x.get(), crop_y.get(), crop_width.get(), crop_height.get()
    scale = zoom_scale.get()
    x1, y1, x2, y2 = x*scale, y*scale, (x+w)*scale, (y+hgt)*scale
    rect_id = canvas.create_rectangle(x1, y1, x2, y2, outline="red", width=2, tag="rect")

    # Corner handles
    handles["tl"] = canvas.create_rectangle(x1-HANDLE_SIZE/2, y1-HANDLE_SIZE/2, x1+HANDLE_SIZE/2, y1+HANDLE_SIZE/2, fill="white", tag="handle")
    handles["tr"] = canvas.create_rectangle(x2-HANDLE_SIZE/2, y1-HANDLE_SIZE/2, x2+HANDLE_SIZE/2, y1+HANDLE_SIZE/2, fill="white", tag="handle")
    handles["bl"] = canvas.create_rectangle(x1-HANDLE_SIZE/2, y2-HANDLE_SIZE/2, x1+HANDLE_SIZE/2, y2+HANDLE_SIZE/2, fill="white", tag="handle")
    handles["br"] = canvas.create_rectangle(x2-HANDLE_SIZE/2, y2-HANDLE_SIZE/2, x2+HANDLE_SIZE/2, y2+HANDLE_SIZE/2, fill="white", tag="handle")

    # Edge handles
    handles["top"] = canvas.create_rectangle((x1+x2)/2-HANDLE_SIZE/2, y1-HANDLE_SIZE/2, (x1+x2)/2+HANDLE_SIZE/2, y1+HANDLE_SIZE/2, fill="cyan", tag="handle")
    handles["bottom"] = canvas.create_rectangle((x1+x2)/2-HANDLE_SIZE/2, y2-HANDLE_SIZE/2, (x1+x2)/2+HANDLE_SIZE/2, y2+HANDLE_SIZE/2, fill="cyan", tag="handle")
    handles["left"] = canvas.create_rectangle(x1-HANDLE_SIZE/2, (y1+y2)/2-HANDLE_SIZE/2, x1+HANDLE_SIZE/2, (y1+y2)/2+HANDLE_SIZE/2, fill="cyan", tag="handle")
    handles["right"] = canvas.create_rectangle(x2-HANDLE_SIZE/2, (y1+y2)/2-HANDLE_SIZE/2, x2+HANDLE_SIZE/2, (y1+y2)/2+HANDLE_SIZE/2, fill="cyan", tag="handle")
    update_preview()

def crop_image():
    if img is None:
        return

    if not crop_output_path.get():
        messagebox.showwarning("Save first", "Please choose save location.")
        return

    try:
        x, y, w, h = crop_x.get(), crop_y.get(), crop_width.get(), crop_height.get()
        cropped = img.crop((x, y, x+w, y+h))

        out_path = crop_output_path.get()
        cropped.save(out_path)

        update_status(f"Cropped: {w}x{h}")
        messagebox.showinfo("Success", f"Cropped image saved:\n{out_path}")

    except Exception as e:
        update_status("Failed")
        messagebox.showerror("Error", str(e))

def update_preview():
    if img is None: return
    x, y, w, h = crop_x.get(), crop_y.get(), crop_width.get(), crop_height.get()
    cropped = img.crop((x, y, x+w, y+h))
    preview_img = cropped.resize((200, 200), Image.Resampling.LANCZOS)
    preview_tk = ImageTk.PhotoImage(preview_img, master=app)
    preview_canvas.delete("all")
    preview_canvas.create_image(0,0,anchor="nw",image=preview_tk)
    preview_canvas.image = preview_tk

def update_status(msg):
    crop_status.set(msg)

# =================== DRAG RECTANGLE ===================
def start_drag(event):
    items = canvas.find_withtag("rect")
    if items:
        x1, y1, x2, y2 = canvas.coords(items[0])
        if x1 <= event.x <= x2 and y1 <= event.y <= y2:
            drag_data["item"] = items[0]
            drag_data["x"] = event.x
            drag_data["y"] = event.y

def drag_motion(event):
    if drag_data["item"] is None: return
    coords = canvas.coords(drag_data["item"])
    if len(coords)!=4: return
    dx, dy = event.x - drag_data["x"], event.y - drag_data["y"]
    canvas.move(drag_data["item"], dx, dy)
    drag_data["x"], drag_data["y"] = event.x, event.y
    scale = zoom_scale.get()
    crop_x.set(max(0,int(min(coords[0]+dx,img.width))))
    crop_y.set(max(0,int(min(coords[1]+dy,img.height))))
    draw_rectangle()
    history.append((crop_x.get(), crop_y.get(), crop_width.get(), crop_height.get()))

def end_drag(event):
    drag_data["item"] = None

# =================== HANDLE DRAGGING ===================
def start_drag_handle(event):
    global active_handle
    handle = canvas.find_withtag("current")
    if handle:
        active_handle = handle[0]
        drag_data["x"], drag_data["y"] = event.x, event.y

def drag_handle(event):
    global aspect_ratio_value
    if active_handle is None: return
    dx, dy = event.x - drag_data["x"], event.y - drag_data["y"]
    drag_data["x"], drag_data["y"] = event.x, event.y

    corner = None
    for k,v in handles.items():
        if v == active_handle: corner=k; break
    if corner is None: return

    coords = canvas.coords(rect_id)
    x1, y1, x2, y2 = coords
    scale = zoom_scale.get()

    if corner in ["tl","tr","bl","br"]:
        if constrain_aspect.get():
            if abs(dx) > abs(dy):
                dy=int(dx/aspect_ratio_value.get())
            else:
                dx=int(dy*aspect_ratio_value.get())
        if corner=="tl": x1+=dx; y1+=dy
        elif corner=="tr": x2+=dx; y1+=dy
        elif corner=="bl": x1+=dx; y2+=dy
        elif corner=="br": x2+=dx; y2+=dy
    elif corner=="top": y1+=dy
    elif corner=="bottom": y2+=dy
    elif corner=="left": x1+=dx
    elif corner=="right": x2+=dx

    canvas.coords(rect_id, x1, y1, x2, y2)
    crop_x.set(max(0,int(min(x1,x2)/scale)))
    crop_y.set(max(0,int(min(y1,y2)/scale)))
    crop_width.set(max(1,int(abs(x2-x1)/scale)))
    crop_height.set(max(1,int(abs(y2-y1)/scale)))
    aspect_ratio_value.set(crop_width.get()/max(1,crop_height.get()))
    draw_rectangle()
    history.append((crop_x.get(), crop_y.get(), crop_width.get(), crop_height.get()))

def end_drag_handle(event):
    global active_handle
    active_handle = None

# ---------------- INFO ----------------
def show_about():
    messagebox.showinfo(
        f"About {APP_NAME}",
        f"{APP_NAME} v{APP_VERSION}\n\n"
        f"{APP_NAME} is a fast, lightweight image cropping tool designed for precise "
        "selection, resizing, and batch processing with live preview.\n\n"

        "Key Features:\n"
        "• Interactive crop rectangle with drag & resize handles\n"
        "• Zoomable canvas with real-time preview\n"
        "• Adjustable X, Y, Width, Height controls\n"
        "• Preset aspect ratios (1:1, 16:9, 4:5, 9:16)\n"
        "• Constrain proportions mode\n"
        "• Batch image navigation (Prev / Next)\n"
        "• Undo / Redo crop history\n"
        "• Keyboard arrow nudging\n"
        "• Save with custom filename and format (PNG / JPG / GIF)\n"
        "• Modern UI powered by ttkbootstrap\n\n"

        "Use Cases:\n"
        "• Crop photos for social media or websites\n"
        "• Prepare thumbnails and profile images\n"
        "• Quickly batch-crop multiple images\n"
        "• Resize images to common aspect ratios\n\n"

        "Tips:\n"
        "1. Open one or more images.\n"
        "2. Drag or resize the crop rectangle.\n"
        "3. Use aspect buttons or sliders for precision.\n"
        "4. Zoom in for detailed adjustments.\n"
        "5. Click Save Cropped to export.\n\n"

        f"{APP_NAME} – Simple, Powerful Image Cropping Made Easy.\n"
        f"{APP_AUTHOR} / Website: {APP_WEBSITE}"
    )

# =================== UI LAYOUT ===================

# App Title
tb.Label(
    app,
    text=f"{APP_NAME}",
    font=("Segoe UI", 18, "bold")
).pack(pady=(10, 2))

# App Subtitle
# App Subtitle
tb.Label(
    app,
    text="Precision cropping with zoom, ratios, and batch tools",
    font=("Segoe UI", 10, "italic"),
    foreground="#9ca3af"
).pack(pady=(0, 10))

# Left frame: canvas + scrollbars
canvas_frame = tb.Frame(app)
canvas_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

canvas = tk.Canvas(canvas_frame, width=600, height=600, bg="#222222")
canvas.grid(row=0, column=0, sticky="nsew")

scroll_y = tk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
scroll_y.grid(row=0, column=1, sticky="ns")
scroll_x = tk.Scrollbar(canvas_frame, orient="horizontal", command=canvas.xview)
scroll_x.grid(row=1, column=0, sticky="ew")

canvas.config(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
canvas_frame.grid_rowconfigure(0, weight=1)
canvas_frame.grid_columnconfigure(0, weight=1)

canvas.bind("<ButtonPress-1>", start_drag)
canvas.bind("<B1-Motion>", drag_motion)
canvas.bind("<ButtonRelease-1>", end_drag)
canvas.tag_bind("handle","<ButtonPress-1>",start_drag_handle)
canvas.tag_bind("handle","<B1-Motion>",drag_handle)
canvas.tag_bind("handle","<ButtonRelease-1>",end_drag_handle)

# Right frame: controls + preview
control_frame = tb.Frame(app)
control_frame.pack(side="right", fill="y", padx=5, pady=5)

# Zoom
tb.Label(control_frame,text="Zoom:").pack(anchor="w")
zoom_slider = tb.Scale(
    control_frame,
    from_=0.1,
    to=3.0,
    orient="horizontal",
    variable=zoom_scale,
    command=lambda v: update_canvas_image()
)

zoom_slider.pack(fill="x", pady=5)

# Crop sliders
tb.Label(control_frame,text="X:").pack(anchor="w")
x_slider = tb.Scale(control_frame, from_=0, to=500, orient="horizontal", variable=crop_x, command=lambda v: draw_rectangle())
x_slider.pack(fill="x")

tb.Label(control_frame,text="Y:").pack(anchor="w")
y_slider = tb.Scale(control_frame, from_=0, to=500, orient="horizontal", variable=crop_y, command=lambda v: draw_rectangle())
y_slider.pack(fill="x")

tb.Label(control_frame,text="Width:").pack(anchor="w")
w_slider = tb.Scale(control_frame, from_=1, to=500, orient="horizontal", variable=crop_width, command=lambda v: draw_rectangle())
w_slider.pack(fill="x")

tb.Label(control_frame,text="Height:").pack(anchor="w")
h_slider = tb.Scale(control_frame, from_=1, to=500, orient="horizontal", variable=crop_height, command=lambda v: draw_rectangle())
h_slider.pack(fill="x")

tb.Checkbutton(control_frame,text="Constrain Proportions",variable=constrain_aspect).pack(anchor="w", pady=5)

# Aspect buttons
aspect_frame = tb.Frame(control_frame)
aspect_frame.pack(pady=5)
tb.Button(aspect_frame, text="1:1", command=lambda: set_aspect(1.0)).pack(side="left", padx=2)
tb.Button(aspect_frame, text="16:9", command=lambda: set_aspect(16/9)).pack(side="left", padx=2)
tb.Button(aspect_frame, text="4:5", command=lambda: set_aspect(4/5)).pack(side="left", padx=2)
tb.Button(aspect_frame, text="9:16", command=lambda: set_aspect(9/16)).pack(side="left", padx=2)

# Preview
preview_canvas = tk.Canvas(control_frame, width=200, height=200, bg="#333")
preview_canvas.pack(pady=10)

# File & batch navigation
file_frame = tb.Frame(control_frame)
file_frame.pack(fill="x", pady=5)

tb.Button(
    file_frame,
    text="Open Images",
    bootstyle="primary",
    command=select_images
).pack(side="left", padx=2)

tb.Button(
    file_frame,
    text="Save Cropped",
    bootstyle="success",
    command=select_crop_output   # <-- open save dialog FIRST
).pack(side="left", padx=2)

tb.Entry(file_frame, textvariable=crop_output_path).pack(
    side="left", fill="x", expand=True, padx=2
)

batch_frame = tb.Frame(control_frame)
batch_frame.pack(pady=5)

tb.Button(batch_frame, text="Prev", bootstyle="info", command=lambda: change_image(-1)).pack(side="left", padx=2)
tb.Button(batch_frame, text="Next", bootstyle="info", command=lambda: change_image(1)).pack(side="left", padx=2)

tb.Button(batch_frame, text="Undo", bootstyle="warning", command=lambda: undo()).pack(side="left", padx=2)
tb.Button(batch_frame, text="Redo", bootstyle="warning", command=lambda: redo()).pack(side="left", padx=2)

tb.Button(batch_frame, text="About", bootstyle="secondary", command=lambda: show_about()).pack(side="left", padx=2)

# Status
tb.Label(control_frame,textvariable=crop_status).pack(pady=5)

# =================== UTILITY ===================
def set_aspect(ratio):
    if img is None:
        return

    img_w = img.width
    img_h = img.height

    # Try fitting by width first
    new_w = img_w
    new_h = int(new_w / ratio)

    # If height too large, fit by height instead
    if new_h > img_h:
        new_h = img_h
        new_w = int(new_h * ratio)

    # Center crop
    new_x = int((img_w - new_w) / 2)
    new_y = int((img_h - new_h) / 2)

    crop_x.set(new_x)
    crop_y.set(new_y)
    crop_width.set(int(new_w))
    crop_height.set(int(new_h))

    aspect_ratio_value.set(ratio)

    draw_rectangle()

def change_image(step):
    global current_index
    if not image_paths: return
    current_index = (current_index+step)%len(image_paths)
    load_image(image_paths[current_index])

def undo():
    if not history: return

    # Save CURRENT state for redo
    redo_stack.append((crop_x.get(), crop_y.get(), crop_width.get(), crop_height.get()))

    # Restore LAST history state
    last = history.pop()

    crop_x.set(last[0])
    crop_y.set(last[1])
    crop_width.set(last[2])
    crop_height.set(last[3])

    draw_rectangle()

def redo():
    if not redo_stack: return

    # Save CURRENT state back to history
    history.append((crop_x.get(), crop_y.get(), crop_width.get(), crop_height.get()))

    # Restore LAST redo state
    last = redo_stack.pop()

    crop_x.set(last[0])
    crop_y.set(last[1])
    crop_width.set(last[2])
    crop_height.set(last[3])

    draw_rectangle()

def update_sliders():
    if img is None:
        return

    x_slider.config(to=img.width)
    y_slider.config(to=img.height)
    w_slider.config(to=img.width)
    h_slider.config(to=img.height)

    crop_x.set(min(crop_x.get(), img.width))
    crop_y.set(min(crop_y.get(), img.height))
    crop_width.set(min(crop_width.get(), img.width))
    crop_height.set(min(crop_height.get(), img.height))

# Keyboard arrow adjustments
def move_rect(event):
    step=1
    if img is None: return
    if event.keysym=="Left": crop_x.set(max(0,crop_x.get()-step))
    elif event.keysym=="Right": crop_x.set(min(img.width,crop_x.get()+step))
    elif event.keysym=="Up": crop_y.set(max(0,crop_y.get()-step))
    elif event.keysym=="Down": crop_y.set(min(img.height,crop_y.get()+step))
    draw_rectangle()

app.bind("<Left>", move_rect)
app.bind("<Right>", move_rect)
app.bind("<Up>", move_rect)
app.bind("<Down>", move_rect)

# =================== RUN APP ===================
app.mainloop()
