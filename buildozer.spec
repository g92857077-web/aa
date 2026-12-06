[app]

title = Focus and Wellness
package.name = focuswellness
package.domain = org.example

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas,wav
version = 1.0.0

requirements = python3,kivy
orientation = portrait
fullscreen = 0

# Android configuration
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.build_tools_version = 35.0.0
android.accept_sdk_license = True

# Permissions
android.permissions =

[buildozer]
log_level = 2
warn_on_root = 1
