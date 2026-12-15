"""Day or night follows the Mac's appearance: no location is read or stored anywhere."""
import re
import subprocess
import unittest

from harness import SRC

PAGES = ["stage.html", "stage2.html", "present"]


class Theme(unittest.TestCase):
    def test_no_location_in_the_code(self):
        for name in PAGES:
            self.assertIsNone(re.search(r"\b(LAT|LON|latitude|longitude)\b", (SRC / name).read_text()), name)

    def is_day(self, name, dark):
        text = (SRC / name).read_text()
        fn = re.search(r"function isDay\(\)\{[^}]*\}", text)
        self.assertIsNotNone(fn, f"{name} has no isDay()")
        fake = ("function matchMedia(q){return{matches:q==='(prefers-color-scheme: dark)'&&%s}};"
                % ("true" if dark else "false"))
        r = subprocess.run(["node", "-e", f"{fake}{fn.group(0)};console.log(isDay())"],
                           capture_output=True, text=True)
        return r.stdout.strip()

    def test_follows_the_mac_appearance(self):
        for name in PAGES:
            self.assertEqual([self.is_day(name, False), self.is_day(name, True)], ["true", "false"], name)


if __name__ == "__main__":
    unittest.main()
