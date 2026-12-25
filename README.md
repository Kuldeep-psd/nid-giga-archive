# NID Giga Archive

**Gigamaps made by students at the National Institute of Design, in one place.** Search them, zoom into the smallest label, and download the originals.

### [Explore the archive →](https://nid-giga-archive.vercel.app)

![The archive's front page, with a search bar, filters and a grid of large, detailed maps](docs/archive.webp)

A gigamap is a very large drawing of a complex subject, such as climate migration or India's healthcare. They are made to fill a wall, so they are hard to share and easy to lose. This archive collects the ones made in the Information Design and Universal Design departments.

- **Zoom all the way in.** Every map opens in a viewer, with shortcuts to its main sections.
- **Search everything.** Titles, subjects and people, and the words on some of the maps.
- **Credit everyone.** Each page names the students who made the map and the faculty who guided it, where known.
- **Download the original** PDF.

## Help the archive grow

| You want to | Do this |
| --- | --- |
| Share a map | [Fill in the map form](https://github.com/Kuldeep-psd/nid-giga-archive/issues/new?template=map-submission.yml). No coding needed |
| Fix a name, credit or detail | [Send a correction](https://github.com/Kuldeep-psd/nid-giga-archive/issues/new?template=correction.yml) |
| Report something broken | [Report a bug](https://github.com/Kuldeep-psd/nid-giga-archive/issues/new?template=bug-report.yml) |
| Improve the website, or add a map yourself | Read [CONTRIBUTING.md](CONTRIBUTING.md) |
| Look after the archive | Read [MAINTAINING.md](MAINTAINING.md) |

These forms are public and need a free GitHub account. Please don't share anyone's personal details without their agreement.

## Run it

Needs Node 24.

```sh
git clone --depth 1 https://github.com/Kuldeep-psd/nid-giga-archive.git
cd nid-giga-archive
npm install
npm run dev
```

Open http://127.0.0.1:4173. There are no keys or accounts to set up.

| Command | What it does |
| --- | --- |
| `npm run check` | Checks every map's details, images and download |
| `npm test` | Tests search, pages, the viewer and downloads |
| `npm run build` | Makes the finished site in `build/` |
| `npm run assets:fetch` | Downloads the original PDFs, for working offline |

## Where things are

| Path | |
| --- | --- |
| `dist/data/archive.json` | Every map's title, credits, subject and sections |
| `dist/assets/` | Previews and zoom tiles, one folder per map |
| `src/` | The website, in React |
| `scripts/add-map.py` | Prepares a new map from a PDF or image |
| `build/` | The finished site. Made by the build, not kept in Git |

`dist/` holds source files here, even though many projects use that name for finished ones. The original PDFs are too big for Git, so they live in [Releases](https://github.com/Kuldeep-psd/nid-giga-archive/releases/tag/archive-assets-v1).

## Licence

[MIT](LICENSE) for the website's code. **The maps belong to the people who made them** and are not covered by it. See [CONTENT_RIGHTS.md](CONTENT_RIGHTS.md), which also explains how to ask for a map to be corrected or removed.

Independent and run by contributors. Not an official NID website. Started by [Kuldeep Singh](https://kuldes.com).
