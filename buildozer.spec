[app]
title = X1N Portal Finder
package.name = x1nportal
package.domain = org.x1n
source.dir = .
source.include_exts = py,kv,png,jpg,atlas
version = 1.4
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.minapi = 23
android.api = 35
android.archs = arm64-v8a
android.permissions = INTERNET
android.allow_cleartext_traffic = True
android.allow_backup = False

[buildozer]
log_level = 2
warn_on_root = 1
