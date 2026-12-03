[app]

# (str) Title of your application
title = Traducteur Kivy

# (str) Package name (android app id)
package.name = traducteur

# (str) Package domain (for android app id)
package.domain = org.codespace

# (str) Application version
version = 1.0

# (str) Summary
summary = Application mobile de traduction (Kivy)

# (str) Description
description = Traducteur mobile Python Kivy utilisant une API de traduction.

# (str) License of your package
license = MIT

# (str) Application author
author = Codespace

# (str) Source code where people can use
source.dir = .

# (bool) check for updates
update.link = https://example.com

# (str) Required python version
requirements = python3,kivy,requests

# (int) Android version code
android.version_code = 1

# (bool) Android App Bundle
android.app_bundle = false

# (str) Orientation (portrait/landscape/all)
orientation = portrait

# (bool) Fullscreen
fullscreen = 0

# (bool) Play Store / Google? (not required, just build)
android.permissions = INTERNET

# (str) main module for app (python file)
# Buildozer utilise le fichier main.py par défaut, mais on le fixe explicitement.
entrypoint = main.py

# (str) Icon configuration (optionnel)
# icon.filename = %(source.dir)s/data/icon.png

# (bool) Use adaptive icon (op).
android.adaptive_icon = 0


[build]

# (str) Application build directory
build_dir = build

# (str) Output directory
bin_dir = bin

# (str) Python interpreter optimization
python.optimizations = 0

# (bool) Clean build each time
clean = 0

# (int) Log level (0-10)
log_level = 2

# (int) Build with release mode
# android.release = 1  (si tu veux)
android.release = 0


[android]

# (str) Target Android SDK
android.sdk = 34

# (str) Target Android NDK
android.ndk = 26b

# (str) NDK API version
android.ndk_api = 29

# (str) Build tools
android.build_tools = 34.0.0

# (bool) Use AndroidX (recommandé)
android.use_androidx = 1

# (bool) Enable gradle
android.gradle = 1

# (bool) Use APK split by ABI (optionnel)
android.arch = arm64-v8a


[layout]

# (str) Kivy input style
# souvent pas nécessaire
#


[presets]

# (str) default preset
#


[services]

# (str) Firebase etc (optionnel)
#


# --- Libs C additionnelles (optionnel) ---
# [custom]
# libraries =

