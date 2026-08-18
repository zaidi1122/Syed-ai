[app]
# (str) Title of your application
title = My AI Assistant

# (str) Package name
package.name = myaiagent

# (str) Package domain (needed for android/ios packaging)
package.domain = org.syedmunazam

# (str) Source code where the main.py lives
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,json

# (str) Application versioning
version = 1.0

# (list) Application requirements
# Yahan humne AI aur phone control ki saari libraries daal di hain
requirements = python3, kivy, huggingface_hub, vosk, sounddevice, piper-tts, android, pyjnius

# (list) Supported orientations
orientation = portrait

# (list) Permissions
# Yeh permissions aapki app ko phone ke features use karne dengi
android.permissions = INTERNET, RECORD_AUDIO, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE, CAMERA, CALL_PHONE, BLUETOOTH, ACCESS_WIFI_STATE, CHANGE_WIFI_STATE

# (int) Target Android API
android.api = 33

# (int) Minimum API your APK will support.
android.minapi = 21

# (list) The Android archs to build for
android.archs = arm64-v8a, armeabi-v7a

# (bool) enables Android auto backup feature
android.allow_backup = True

[buildozer]
# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2
#done
