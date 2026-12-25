BLEND_FILE = '/content/drive/MyDrive/Blender/Backroom.blend'
OUTPUT_DIR = '/content/drive/MyDrive/Blender/frames/frame_####'
START_FRAME = 1
END_FRAME = 150

!rm -rf blender blender-5.3.0-linux-x64 blender.tar.xz

url = 'https://mirror.blender.org/release/Blender5.3/blender-5.3.0-linux-x64.tar.xz'
!wget -q -U "Mozilla/5.0" -O blender.tar.xz "{url}"
!tar -xf blender.tar.xz
!mv blender-5.3.0-linux-x64 blender
!rm -f blender.tar.xz

!./blender/blender --version
!./blender/blender -b "{BLEND_FILE}" \
  -o "{OUTPUT_DIR}" \
  -s {START_FRAME} -e {END_FRAME} -a -- --cycles-device OPTIX
