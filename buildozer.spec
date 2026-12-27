[app]
title = Offline Drums
package.name = offlinedrums
package.domain = org.music
source.dir = .
source.include_exts = py,png,jpg,kv,wav
version = 0.1
requirements = python3,kivy==2.3.0
orientation = portrait
fullscreen = 1

android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
