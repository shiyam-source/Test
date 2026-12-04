# X playbook: 70 posts for December 2026

Seven proven X formats, ten posts each, written for Shiyam Sunder (@shiyam_sj), with every visual asset rendered.

- **POSTS.md**: all 70 posts, ready to paste, with the posting calendar (7 to 31 Dec) and the files to attach to each post.
- **assets/**: the full-resolution images to upload. f1 and f6 are document pages (attach in page order), f2 swipe files, f3 thread hero + bonus images, f7 annotated source screenshots.
- **site/**: the playbook page (published as a private artifact) with JPEG previews.
- **SOURCES.md**: every number used, with its source and date. Vendor-published numbers are marked.

| Format | From | Asset |
|---|---|---|
| F1 The 2-4 page doc | @irabukht | 2-4 document pages |
| F2 The swipe file | @ryangrowthh | one swipe-file image |
| F3 The countdown thread | @ryangrowthh | hero + bonus image; item screenshots you capture (shot list in POSTS.md) |
| F4 The two-beat line | @bencera | text only |
| F5 If I had to start over | @bencera | text only |
| F6 The two-page case study | @spreadjam | 2 document pages |
| F7 The annotated breakdown | @spreadjam | real source screenshot, red box + arrows |

## Editing and re-rendering

All copy lives in `content/*.py`; name, handle and brand line in `content/config.py`. Then:

```
cd build && ./render_all.sh          # every asset + POSTS.md
python3 make_playbook.py             # rebuild site/
```

Needs python3 with Pillow, node with Playwright (Chromium), and the fonts Inter, Liberation Sans and JetBrains Mono.
F7 screenshots are drawn from the captures in `build/f7src/` (page image + phrase positions, taken 4 Dec 2026).
