[app]

title = Focus & Wellness
package.name = focuswellness
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,wav
version = 1.0.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# Android settings
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# App permissions: none required by the current app.
android.permissions =

# Buildozer settings
[buildozer]
log_level = 2
warn_on_root = 1
