# Blender Render Saver

A Python project that helps reduce rendering time for Blender Cycles animations by using Google Colab's cloud GPU.

Instead of relying entirely on your computer's hardware, this project uses an NVIDIA T4 GPU available through Google Colab to render Blender frames.

All you need is:
- A Blender project.
- A Google Drive account.
- Google Colab.

The entire process can be run through Google Colab.

## Features

- Loads your Blender file directly from Google Drive.
- Saves rendered frames into a separate folder in Google Drive.
- Automatically numbers frames in the correct order.
- Allows you to select specific frame ranges.
- Uses Google Colab's GPU for rendering.
- Can significantly reduce rendering time compared with my local setup.

The initial setup takes a couple of minutes, but the time saved during rendering can be substantial.

## Project Files

| File | Purpose |
|---|---|
| `blender.py` | The main Colab script that downloads Blender and handles the rendering process. |

---

# Getting Started

## Step 1 — Create Something in Blender

First, let your creativity run wild!

Once your project is ready, make a few changes to prepare it for rendering.

1. Open **Render Properties**.
2. Change the render engine to **Cycles**.
3. Scroll down to **Performance**.
4. Under Final Render, enable **Persistent Data**.
<img width="335" height="327" alt="image" src="https://github.com/user-attachments/assets/83dc26e9-94e0-4588-bc7d-f621df192182" />

Persistent Data allows Blender to reuse certain data between frames instead of calculating everything from scratch. This can help improve animation rendering performance.

Finally, save your project.

Before moving to Google Drive:

1. Go to **File → External Data**.
2. Select **Pack Resources**.
3. Save your Blender file again.
<img width="627" height="628" alt="image" src="https://github.com/user-attachments/assets/a951dbba-4a94-401b-97de-efa17d0b5c23" />

This ensures that external resources, such as textures, are included with your project.

## Step 2 — Google Drive

Open Google Drive and create a folder called:

`Blender`

Upload your `.blend` project into this folder.

That's it!

## Step 3 — Open Google Colab

Open Google Colab:

https://colab.research.google.com/

Create a new notebook.

Before connecting, open the dropdown beside the Connect button.

1. Select **Change runtime type**.
2. Under Hardware accelerator, select **T4 GPU**, if available.
3. Save your settings.
4. Click **Connect**.
<img width="752" height="758" alt="image" src="https://github.com/user-attachments/assets/cc5e1a09-ef5e-4ed2-9891-4a388c0d8f8d" />

This gives your notebook access to Google's GPU hardware when available.

## Step 4 — Connect Google Drive

Run these lines in a Colab code cell:

```python
import os
from google.colab import drive

drive.mount('/content/drive')
```

Google will ask for permission to access your Drive. Grant the permission.

Once connected:

1. Open the Files panel in Colab.
2. Expand the `drive` folder.
3. Expand `MyDrive`.
4. Find the `Blender` folder you created.
5. Click the three dots beside your `.blend` file.
6. Select **Copy path**.
<img width="507" height="452" alt="image" src="https://github.com/user-attachments/assets/1d998300-41ff-46e5-acc1-2cb5a556cf54" />

Now paste the path into the script:

```python
BLEND_FILE = 'Paste your Blender file path here'
```

Next, define where you want your rendered frames to be saved:

```python
OUTPUT_DIR = '/content/drive/MyDrive/Blender/frames/frame_####'
```

The `####` tells Blender to number the frames automatically.

You can also change the frame range:

```python
START_FRAME = 1
END_FRAME = 5
```

I recommend starting with a small range of around 5 frames to make sure everything works correctly.

Once you've confirmed the render is successful, you can increase the range.

## Step 5 — Run the Rendering Script

Open `blender.py` from this repository and copy its contents into a Colab code cell.

Before running it, check the Blender version mentioned in the download URL.

My script currently downloads Blender 5.3.0. If you are using another version, update the download URL and extracted folder name accordingly.

For example:

If you are using Blender 4.5.0 instead of 5.3.0:

Change Blender5.3 in the download URL to the correct release folder for your version.

Change blender-5.3.0-linux-x64 to blender-4.5.0-linux-x64 in the extraction command.

Now run the code.

Now run the code.

The script will:

1. Remove any previous Blender downloads or incomplete extractions.
2. Download Blender 5.3.0.
3. Extract Blender.
4. Check the installed Blender version.
5. Open your project in background mode.
6. Render the selected frame range using Cycles with OptiX.
7. Save the rendered frames directly to Google Drive.

Once rendering begins, you can monitor the output in the Colab cell.

---

# Performance and Limitations

## Rendering Time Comparison

I conducted an experiment using 25 frames from a Blender project.

The settings were:
- Render engine: Cycles
- Samples: 64
- Frames: 25

Here were my results:

| Rendering Method | Approx. Time Per Frame | Total Time |
|---|---:|---:|
| Local Blender rendering | 9 minutes | Around 4 hours |
| Google Colab T4 GPU | 1 minute | Around 30 minutes, including initial setup |

That's a substantial improvement!

These results are from my own testing. Actual performance will vary depending on the complexity of your scene, render settings and available GPU.

## Final Results — Quality Comparison

I tested this project using the **Backroom tutorial by Blender Guru**.

Below are two renders of the same scene:

**Local Blender Rendering**

<img width="1920" height="1080" alt="frame_0001" src="https://github.com/user-attachments/assets/0a494c09-3de7-4a25-a19c-3c455f081867" />

**Google Colab T4 Rendering**

<img width="1920" height="1080" alt="frame_0001" src="https://github.com/user-attachments/assets/b942fba2-45ef-4ff4-8498-dd3cd8682487" />

As you can see, there is no noticeable difference in visual quality between the two renders.

The objective was to reduce rendering time without compromising the final output quality.

## Google Colab Usage Limits

Since this project uses Google's free GPU resources, there are limitations.

- GPU availability is not guaranteed.
- Runtime sessions have usage and time restrictions.
- A session may disconnect unexpectedly.
- Rendering speed can vary.

Based on my testing, I recommend keeping individual rendering sessions to around 2 hours.

I also found that rendering approximately 150 frames in one session was a reasonable target for my projects. This is only an estimate, not a guaranteed limit.

If you have more frames to render, divide them into smaller ranges and continue in another session.

For example:
- Session 1: Frames 1–150.
- Session 2: Frames 151–300.
- Session 3: Frames 301–450.

Once rendering is complete, go to **Runtime → Disconnect and delete runtime**.

This disconnects your session and releases its resources.

## GPU Availability

Sometimes, Colab may not provide a T4 GPU immediately because availability depends on demand and account usage.

If you cannot get a GPU, try again later.

It may take a little patience, but the time saved during rendering can make the effort worthwhile.

---

## Technologies Used

- Python
- Google Colab
- Google Drive
- Blender
- NVIDIA T4 GPU
- Cycles
- OptiX

## AI Assistance and Learning

AI tools were used to help generate the Python code, troubleshoot errors and improve its functionality.

No AI was used to create the Blender scene or its artistic elements.

I believe creativity is something that should not be handed over to AI.

I am actively learning the Python concepts used in this project. My goal is not just to build a working application, but also to understand how each component works and gradually become capable of developing and maintaining it independently.

This project is part of my ongoing journey of learning Python through practical, real-world projects.

## Author

**Tanvir Singh Aneja**

GitHub: https://github.com/TanvirSinghAneja
