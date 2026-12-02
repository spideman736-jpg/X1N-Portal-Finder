import re
import threading
import urllib.request
import urllib.error
import urllib.parse

from kivy.app import App
from kivy.clock import Clock
from kivy.core.clipboard import Clipboard
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Line, RoundedRectangle

PROBE_URL = "http://connectivitycheck.gstatic.com/generate_204"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

class HackerBackground(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas:
            Color(0.008, 0.015, 0.035, 1)
            self.bg = Rectangle(pos=self.pos, size=self.size)
            Color(0.015, 0.12, 0.32, 0.22)
            self.glow = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *_):
        self.bg.pos = self.pos
        self.bg.size = self.size
        self.glow.pos = self.pos
        self.glow.size = self.size

class X1NApp(App):
    def build(self):
        Window.clearcolor = (0.008, 0.015, 0.035, 1)
        self.found_url = None
        root = FloatLayout()
        root.add_widget(HackerBackground())

        lines = [
            "01001000  X1N  101101", "PORTAL_DISCOVERY // ACTIVE",
            "HTTP_PROBE // GENERATE_204", "NETWORK_ROUTE_SCAN",
            "SYSTEM_READY // BLUE_CORE", "010101 110010 001",
            "CAPTIVE_PORTAL // DETECTOR", "REDIRECT_CAPTURE // ENABLED",
            "01001110 01000001 01001001", "LOCAL_WIFI // INSPECT"
        ]
        for i, line in enumerate(lines):
            root.add_widget(Label(
                text=line, color=(0.12, 0.55, 1.0, 0.20),
                font_size=dp(10), font_name="RobotoMono",
                size_hint=(1, None), height=dp(22),
                pos_hint={"x": 0, "top": 0.98 - i * 0.065},
                halign="left"
            ))

        panel = BoxLayout(
            orientation="vertical", spacing=dp(10),
            padding=[dp(18), dp(18), dp(18), dp(14)],
            size_hint=(0.94, None), height=dp(510),
            pos_hint={"center_x": 0.5, "center_y": 0.49}
        )
        with panel.canvas.before:
            Color(0.012, 0.025, 0.055, 0.97)
            self.panel_bg = RoundedRectangle(pos=panel.pos, size=panel.size, radius=[dp(18)])
            Color(0.08, 0.42, 0.95, 1)
            self.panel_border = Line(
                rounded_rectangle=(panel.x, panel.y, panel.width, panel.height, dp(18)),
                width=1.3
            )
        panel.bind(pos=self.update_panel, size=self.update_panel)

        panel.add_widget(Label(
            text="[b]X1N PORTAL FINDER[/b]", markup=True,
            color=(0.22, 0.62, 1, 1), font_size=dp(25),
            size_hint_y=None, height=dp(42)
        ))
        panel.add_widget(Label(
            text="CAPTIVE PORTAL URL DETECTOR",
            color=(0.58, 0.75, 0.95, 1), font_size=dp(10),
            size_hint_y=None, height=dp(20)
        ))

        self.result = Label(
            text="CONNECT TO A WI-FI NETWORK\nTHEN PRESS FIND URL",
            color=(0.92, 0.97, 1, 1), font_size=dp(12),
            halign="left", valign="middle",
            size_hint_y=None, height=dp(155)
        )
        self.result.bind(size=lambda obj, value: setattr(obj, "text_size", value))
        with self.result.canvas.before:
            Color(0.02, 0.055, 0.11, 1)
            self.result_bg = RoundedRectangle(pos=self.result.pos, size=self.result.size, radius=[dp(10)])
            Color(0.08, 0.38, 0.85, 1)
            self.result_border = Line(
                rounded_rectangle=(self.result.x, self.result.y, self.result.width, self.result.height, dp(10)),
                width=1
            )
        self.result.bind(pos=self.update_result, size=self.update_result)

        find_btn = self.make_button("⌕   FIND PORTAL URL")
        find_btn.bind(on_release=self.find_url)
        self.copy_btn = self.make_button("▣   COPY FOUND URL")
        self.copy_btn.disabled = True
        self.copy_btn.opacity = 0.45
        self.copy_btn.bind(on_release=self.copy_url)

        panel.add_widget(self.result)
        panel.add_widget(find_btn)
        panel.add_widget(self.copy_btn)
        panel.add_widget(Label(
            text="[b]TG DEVELOPER[/b]  @naing738",
            markup=True, color=(0.35, 0.72, 1, 1),
            font_size=dp(12), size_hint_y=None, height=dp(22)
        ))
        panel.add_widget(Label(
            text="[b]CHANNEL[/b]  https://t.me/xizohack",
            markup=True, color=(0.35, 0.72, 1, 1),
            font_size=dp(11), size_hint_y=None, height=dp(22)
        ))
        panel.add_widget(Label(
            text="X1N PROJECT  //  BLUE TERMINAL",
            color=(0.22, 0.55, 0.92, 1),
            font_size=dp(9), size_hint_y=None, height=dp(16)
        ))
        root.add_widget(panel)
        return root

    def update_panel(self, widget, *_):
        self.panel_bg.pos = widget.pos
        self.panel_bg.size = widget.size
        self.panel_border.rounded_rectangle = (
            widget.x, widget.y, widget.width, widget.height, dp(18)
        )

    def update_result(self, widget, *_):
        self.result_bg.pos = widget.pos
        self.result_bg.size = widget.size
        self.result_border.rounded_rectangle = (
            widget.x, widget.y, widget.width, widget.height, dp(10)
        )

    def make_button(self, text):
        return Button(
            text=text, size_hint_y=None, height=dp(50),
            background_normal="", background_down="",
            background_color=(0.035, 0.20, 0.52, 1),
            color=(0.92, 0.97, 1, 1),
            font_size=dp(14), bold=True
        )

    def find_url(self, *_):
        self.found_url = None
        self.copy_btn.disabled = True
        self.copy_btn.opacity = 0.45
        self.result.text = "SCANNING CONNECTED NETWORK...\nCHECKING PORTAL REDIRECT"
        threading.Thread(target=self.scan_portal, daemon=True).start()

    def scan_portal(self):
        opener = urllib.request.build_opener(NoRedirect)
        request = urllib.request.Request(
            PROBE_URL,
            headers={"User-Agent": "X1N-Portal-Finder/1.3"},
            method="GET"
        )
        try:
            response = opener.open(request, timeout=8)
            status = response.getcode()
            location = response.headers.get("Location")
            body = response.read(65536).decode("utf-8", errors="ignore")
            response.close()
        except urllib.error.HTTPError as exc:
            status = exc.code
            location = exc.headers.get("Location") if exc.headers else None
            try:
                body = exc.read(65536).decode("utf-8", errors="ignore")
            except Exception:
                body = ""
        except Exception as exc:
            Clock.schedule_once(
                lambda dt: self.show_result(
                    "SCAN FAILED\n" + str(exc) + "\n\nCheck Wi-Fi and internet permission."
                ), 0
            )
            return

        # A redirect Location header is the most reliable portal URL signal.
        if location:
            found = urllib.parse.urljoin(PROBE_URL, location)
            Clock.schedule_once(lambda dt: self.show_found(found, status), 0)
            return

        # Some portals return an HTML page instead of an HTTP redirect.
        if status == 200:
            match = re.search(r'https?://[^\s\"\'<>]+', body, re.IGNORECASE)
            if match:
                found = match.group(0).rstrip(").,;")
                Clock.schedule_once(lambda dt: self.show_found(found, status), 0)
            else:
                Clock.schedule_once(
                    lambda dt: self.show_result(
                        "PORTAL RESPONSE DETECTED (HTTP 200)\n"
                        "But no full portal URL was exposed in the response.\n"
                        "Open Android's Wi-Fi sign-in notification if available."
                    ), 0
                )
            return

        if status == 204:
            Clock.schedule_once(
                lambda dt: self.show_result(
                    "NO PORTAL REDIRECT FOUND\nHTTP 204: Internet check passed.\n"
                    "This Wi-Fi may not require a sign-in portal."
                ), 0
            )
            return

        Clock.schedule_once(
            lambda dt: self.show_result(
                f"NO PORTAL URL FOUND\nHTTP STATUS: {status}\n"
                "The network did not provide a redirect URL."
            ), 0
        )

    def show_found(self, url, status):
        self.found_url = url
        self.result.text = f"PORTAL URL FOUND  |  HTTP {status}\n\n{url}"
        self.copy_btn.disabled = False
        self.copy_btn.opacity = 1.0

    def show_result(self, message):
        self.found_url = None
        self.result.text = message
        self.copy_btn.disabled = True
        self.copy_btn.opacity = 0.45

    def copy_url(self, *_):
        if not self.found_url:
            self.result.text = "NO PORTAL URL FOUND YET\nPRESS FIND URL FIRST"
            return
        Clipboard.copy(self.found_url)
        self.result.text = "COPIED TO CLIPBOARD\n\n" + self.found_url

if __name__ == "__main__":
    X1NApp().run()
