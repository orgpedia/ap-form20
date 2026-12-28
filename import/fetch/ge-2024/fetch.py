"""Lok Sabha 2024, Andhra Pradesh: the Chief Electoral Officer's page has a PDF for each of the 25 parliamentary
constituencies, "01-Araku (ST) PC (OK).pdf". Run it with: make fetch NAME=ge-2024 (the template's spec.md §E16a)."""

import re
from urllib.parse import unquote

from ecform20.imp.fetching import Fetch

PAGE = "https://ceoandhra.nic.in/ceoap_new/ceo/Form20_PC%20-%202024.html"

f = Fetch(__file__)
links = f.links(PAGE, r"/\d+-[^/]*\.pdf$")
print(f"{len(links)} files on the page (25 constituencies)")
for url, text in links:
  number = int(re.search(r"/(\d+)-[^/]*$", unquote(url))[1])
  f.get(url, election="ge-2024", pc_no=number, pc_name=text.strip(" ."), source_page=PAGE, link_text=text, counted_on="2024-06-04")
f.done()
