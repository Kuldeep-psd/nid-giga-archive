# Contributing to NID Giga Archive

Thank you for helping keep the archive accurate, useful and easy to explore. Small fixes to credits, descriptions, accessibility and navigation are welcome.

## Choose a route

**Have a map to share?** Open a [map submission](https://github.com/Kuldeep-psd/nid-giga-archive/issues/new?template=map-submission.yml) with a public link to the original file, its batch, and the names printed on it. You don't need to write code or prepare anything.

**Found an error?** Use the [correction form](https://github.com/Kuldeep-psd/nid-giga-archive/issues/new?template=correction.yml) for content, or the [bug report](https://github.com/Kuldeep-psd/nid-giga-archive/issues/new?template=bug-report.yml) for the website. Say which map or page it is.

**Want to change the code, or add a map yourself?** Fork the repository, make a branch, run the checks below and open a pull request that says what changes for visitors. Add a screenshot if it changes how something looks. Never commit passwords, private contact details, paths from your own computer or temporary files.

Issues and pull requests are public. For a rights or privacy concern, email [ks00347@gmail.com](mailto:ks00347@gmail.com) instead.

## Development

Use Node.js 24 LTS.

```sh
npm ci
npm run dev
```

The archive runs at [localhost:4173](http://127.0.0.1:4173/). Edit the React components and hooks in `src/`; Vite updates the browser as you work. The root `index.html` is the application entry. Catalog data, shared CSS, search utilities, site configuration and public assets remain in `dist/`. The original PDFs can be fetched for offline work with `npm run assets:fetch`; they remain outside Git.

Use React state and effects for interface behaviour and React Router links for internal navigation. Collection filters use query parameters; map routes are `/maps/:id`, and About is `/about`. Keep legacy query and hash URLs working when changing routes. Do not add manual `innerHTML` page rendering or document-level click routing alongside React. The map viewer is a shared component that manages OpenSeadragon through its lifecycle.

Before submitting changes, run:

```sh
npm run check
npm test
npm run build
```

Check visible changes at desktop and phone widths, in light and dark modes, with keyboard navigation. For viewer changes, include a portrait map, section navigation, loading/retry behaviour and a PDF download. Verify direct route refreshes, Back navigation and scroll restoration when changing navigation. Use temporary fixtures for scale or missing-data checks; do not add synthetic projects to the real catalog. The scenario server uses the generated `build/`, so run the build before starting a scenario.

## Keep every map consistent

All current and future maps use `src/components/ProjectPage.jsx` and `src/components/MapViewer.jsx`, with the OpenSeadragon adapter in `src/lib/viewer.js`. Add metadata and assets, not a separate HTML page, route implementation or CSS theme.

The shared details format is:

1. One overview paragraph, followed by known methods.
2. Exactly **Batch** and **Team** in the facts column.
3. Separate **Contributors** and **Guided by** rows, then the batch back-link.

Verified duration and institution can remain in metadata but must not add facts rows. Optional process text joins the overview. Credit rows keep the same spacing and separators. Unknown source facts stay omitted; the template displays “Not recorded” for missing credits or team size. Check the printed artwork before treating credits as unknown.

Use shared CSS and theme tokens. Preserve the artwork’s proportions and colours. Do not add generic “Systems design”, “Systems thinking” or “Systems mapping” descriptors, project-specific decorations, site footers, visible result counters or “The complete map” labels. The landing page remains All gigamaps, and contributor contact stays in About.

Collections scroll with the native document. Keep search and navigation pinned, the collection heading visually hidden, and the tile/list toggle beside the filters. Do not forward wheel events to a nested results panel or switch the frame between pinned and static positioning while scrolling or resizing. Short viewports may scroll inside the search panel while the frame stays stable.

## Add a map

You need the original PDF, or a full-size PNG or JPEG, and Python 3.11 or later.

1. **Read the map.** Note the title, batch, contributors and guides exactly as printed. Leave out anything you can't confirm. Don't guess a batch from the file's date.
2. **Install the tools**, once:

   ```sh
   npm install
   python3 -m venv .venv
   .venv/bin/pip install -r scripts/requirements.txt
   ```

3. **Prepare the map:**

   ```sh
   .venv/bin/python scripts/add-map.py "The map.pdf" --id the-map --title "The map" --batch 2026
   ```

   This makes the preview, the zoom tiles and the download, and adds a draft entry at the end of `dist/data/archive.json`. The `--id` becomes the page's address.
4. **Fill in the entry.** Replace every line that says "Replace with", then add the names:

   ```json
   "contributors": ["First Name", "Second Name"],
   "guides": ["Guide Name"],
   ```

   `domains` is the broad area, `topics` are the specific subjects and `tags` are the short labels on the card. The filters pick them up by themselves. Add `methods` only if you know them.
5. **Check it.** Run `npm run check`, then `npm run dev`. Look at the page on a computer and at phone width, and try zoom, search and the filters.
6. **Open a pull request** with a public link to the original file. A maintainer uploads the PDF before merging, as described in [MAINTAINING.md](MAINTAINING.md).

To start again, delete the map's entries from `archive.json` and `downloads.json`, its folders in `dist/assets/` and `sources/`, and its PDF in `dist/downloads/`.

### Section shortcuts

`regions` are optional jumps to parts of a map. Each has an `id`, a `title`, a `description` and `bounds`, written as `[x, y, width, height]`. All four are measured as fractions of the map's **width**, including the height. On a map twice as wide as it is tall, the bottom edge is at 0.5. The id `whole` is reserved. Leave `regions` as `[]` if none are needed.

### Original files

Never commit the original PDFs or replace one with a compressed copy. They are kept in [GitHub Releases](https://github.com/Kuldeep-psd/nid-giga-archive/releases), and `dist/data/downloads.json` records each file's address, size and SHA-256 hash. `add-map.py` fills this in. Keep published filenames as they are, so old links go on working. If the artwork itself changes, add it under a new name.

Only share artwork you are entitled to submit. Submitting a map does not change who owns it or place it under the website's MIT license. See [CONTENT_RIGHTS.md](CONTENT_RIGHTS.md).

### Searchable text for image maps

`add-map.py` turns a PNG or JPEG into a PDF without losing quality, but its text can't be searched. That is fine for most maps.

To add searchable text, use `scripts/prepare-image-map.py` in `pdf` mode with a file of recognised words. Start from a `config.example.json` in `sources/image-import/` and save yours as `config.json`, which Git ignores. On a Mac, `scripts/ocr-image.swift` makes the words file; the commands are at the top of it. On other systems, use the same format and set `font` to a TrueType font on your computer. Do this before the PDF is published, then update its size and hash. Recognised text is never proof of how a name is spelled.

## Review expectations

Keep pull requests focused, explain the problem and resulting behaviour, and retain third-party license notices. When updating runtime dependencies, update `dist/assets/vendor/react-runtime-LICENSES.txt` from the installed package licenses. Changes to the shared template or viewer must work for every map, including future entries with optional metadata. CI must pass before merging. Be considerate when discussing student work and credit corrections.
