#!/usr/bin/env python3
"""Check a static site's pages before publishing. Read-only, no network, stdlib only.

Reports: broken internal links and anchors, tab links that go nowhere, repeated ids,
images without alt text, missing titles or page language, and leftover draft markers.
Usage: python3 check_site.py [site-root]   (exit 0 means nothing was found)
"""
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

MARKERS = re.compile(r"\[VERIFY\]|\bTODO:|\bTKTK\b|lorem ipsum|^(?:<{7} |>{7} )", re.I | re.M)
TAB_CALL = re.compile(r"goTo(?:Tab|Card)\(\s*['\"]([\w-]+)['\"](?:\s*,\s*['\"]([\w-]+)['\"])?")


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids, self.refs, self.problems = {}, [], []
        self.title = self.lang = self.redirect = False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a, line = dict(attrs), self.getpos()[0]
        if a.get("id"):
            if a["id"] in self.ids:
                self.problems.append((line, f'id "{a["id"]}" is already used on line {self.ids[a["id"]]}'))
            self.ids.setdefault(a["id"], line)
        if tag == "a" and a.get("name"):
            self.ids.setdefault(a["name"], line)
        if tag == "html":
            self.lang = bool(a.get("lang"))
        if tag == "title":
            self.title = True
        if tag == "meta" and (a.get("http-equiv") or "").lower() == "refresh":
            self.redirect = True
        if tag == "img" and "alt" not in a:
            self.problems.append((line, f'image has no alt text: {(a.get("src") or "")[:60]}'))
        for key in ("href", "src", "poster"):
            if a.get(key):
                self.refs.append((line, a[key]))
        for part in (a.get("srcset") or "").split(","):
            if part.strip() and not part.strip().startswith("data:"):
                self.refs.append((line, part.split()[0]))


def check(root):
    listed = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "*.html"],
                            cwd=root, capture_output=True, text=True, check=True).stdout.split("\n")
    config = root / "_config.yml"
    excluded = re.findall(r"^\s+-\s+(.+?)/?\s*$", config.read_text(), re.M) if config.exists() else []
    hidden = lambda rel: any(p.startswith(".") for p in Path(rel).parts) or any(
        rel == e or rel.startswith(e + "/") for e in excluded)
    texts = {root / f: (root / f).read_text(encoding="utf-8", errors="replace")
             for f in listed if f and (root / f).exists() and not hidden(f)}
    pages = {path: Page(text) for path, text in texts.items()}
    host = (root / "CNAME").read_text().strip() if (root / "CNAME").exists() else None
    found = []
    for path, page in pages.items():
        add = lambda line, msg: found.append(f"{path.relative_to(root)}:{line}: {msg}")
        for line, msg in page.problems:
            add(line, msg)
        if not page.title:
            add(1, "page has no title")
        if not page.lang and not page.redirect:
            add(1, "html tag has no lang")
        text = texts[path]
        for m in MARKERS.finditer(text):
            add(text.count("\n", 0, m.start()) + 1, f"draft marker: {m.group().strip()}")
        for m in TAB_CALL.finditer(text):
            for name in filter(None, m.groups()):
                if not {name, "tab-" + name, "pane-" + name} & page.ids.keys():
                    add(text.count("\n", 0, m.start()) + 1, f'link to "{name}", which is not on the page')
        for line, ref in page.refs:
            url = urlsplit(ref.strip())
            own = host and url.netloc in (host, "www." + host)
            if (url.scheme and not own) or (url.netloc and not own) or "${" in ref:
                continue
            rel = unquote(url.path)
            target = path if not rel else (root / rel.lstrip("/") if own or rel.startswith("/") else path.parent / rel).resolve()
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                add(line, f"broken link: {ref[:100]}")
            elif target.is_relative_to(root) and hidden(target.relative_to(root).as_posix()):
                add(line, f"link to a file that is not published: {ref[:100]}")
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                add(line, f"link to a missing section: {ref[:100]}")
    return len(pages), found


if __name__ == "__main__":
    site = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    count, problems = check(site)
    print("\n".join(problems))
    print(f"{count} pages checked, {len(problems)} problem(s)")
    sys.exit(1 if problems or not count else 0)
