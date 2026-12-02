# X1N Portal Finder v1.4

FIND PORTAL URL sends an HTTP GET request to the configured Android connectivity-check endpoint:
http://connectivitycheck.gstatic.com/generate_204

The app does not simply copy the probe URL. It checks the HTTP response without automatically following redirects:
- HTTP 3xx + Location header: displays the complete redirected portal URL.
- HTTP 200: checks the response for an absolute URL; if none is exposed, reports that the portal response did not reveal its URL.
- HTTP 204: reports that no captive-portal redirect was detected.
- Other network errors/statuses: reports that no portal URL could be confirmed.

COPY FOUND URL copies exactly the URL found by the scan.

Important limitations:
- This works only if the connected Wi-Fi network exposes its portal through the HTTP probe response.
- Some networks do not redirect this probe, return a page without an absolute URL, or use Android's Captive Portal API instead. In those cases the app may not be able to discover the login URL.
- The app does not bypass login, passwords, payment, or network access controls.

## Run in Pydroid 3
Install Kivy in Pydroid 3, open `main.py`, and run it. Android Internet permission is required for network scanning.

## Build APK
Pydroid 3 runs the Python app but does not package it as an APK. Upload this project to GitHub with the `.github/workflows/build-apk.yml` file, then run Actions → Build X1N Portal Finder APK. Download the `X1N-Portal-Finder-APK` artifact after the workflow succeeds.
