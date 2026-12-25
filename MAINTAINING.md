# Looking after the archive

For whoever runs this next. You need a GitHub account with write access. Nothing here costs money, and there are no passwords or keys in the code.

## The regular work

**Someone sends a map.** It arrives as an [issue](https://github.com/Kuldeep-psd/nid-giga-archive/issues) with a link to the file.

1. Open the file. Check that the title, batch, contributors and guides match what is printed on the map. Ask in the issue if something is unclear. Never guess a name.
2. Follow [Add a map](CONTRIBUTING.md#add-a-map). One command makes the images, and you write the description.
3. Upload the PDF **before** merging, so the download works as soon as the page is live:

   ```sh
   gh release upload archive-assets-v1 dist/downloads/the-map-id.pdf --repo Kuldeep-psd/nid-giga-archive
   ```

   Without the `gh` tool, open [the release](https://github.com/Kuldeep-psd/nid-giga-archive/releases/tag/archive-assets-v1), choose Edit and drag the file in.
4. Merge, then open the live page and try the download.

**Someone sends a correction.** Check it against the map itself, then edit `dist/data/archive.json`. You can do this on github.com with the pencil button. Open it as a pull request so the checks run.

**Someone asks for a map to be removed.** Take it down first and discuss afterwards. Delete its entry in `dist/data/archive.json` and `dist/data/downloads.json`, its folders in `dist/assets/` and `sources/`, and its PDF from the release. The images stay in Git's history. If the person needs them gone from there too, ask [GitHub Support](https://support.github.com).

**Someone opens a pull request.** Merge only when the "Archive checks" test is green. If it changes how the site looks, open it on a phone and a computer, in light and dark.

**Dependabot opens a pull request.** This happens about once a month, to update packages. If the checks are green, merge it. If a check fails, leave it until someone can look. If React or React Router changed, update the version numbers in `dist/assets/vendor/react-runtime-LICENSES.txt`.

## How the site goes live

Vercel builds the `main` branch after every merge and publishes it in about a minute. Settings are in `vercel.json`.

If a change breaks the site, open the pull request that caused it and press **Revert**. In a hurry, the owner of the Vercel project can also restore the previous version there with **Instant Rollback**.

The Vercel project belongs to the person who set it up. You can review and merge without access to it.

## Add another maintainer

On GitHub: Settings, Collaborators, Add people. Two or three people is best, so the archive never depends on one.

## Move it to a new owner

GitHub organisations are free and suit this well, because people can come and go.

1. On GitHub: Settings, Transfer ownership. Old links and downloads keep redirecting, as long as nobody makes a new repository with the old name.
2. The new owner [imports the repository into Vercel](https://vercel.com/new). It needs no settings. The site gets a new address unless the old Vercel project is handed over too.
3. Replace `Kuldeep-psd/nid-giga-archive` everywhere. This lists the places:

   ```sh
   git grep -l Kuldeep-psd
   ```

4. Replace the contact email in `CONTENT_RIGHTS.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/correction.yml` and the About page (`src/components/AboutPage.jsx`). Someone must read that inbox, because it receives removal requests.
5. Run `npm run check` and `npm test`. A few tests check the address and email, and will tell you which ones to update.

## Open the Google Form

The About page says a Google Form is coming soon. When there is one, put its link in `dist/site-config.js` as `submissionFormUrl`. The page changes by itself.

## Once a year

- Check that the version of Node in `package.json`, `.nvmrc` and `.github/workflows/check.yml` is [still supported](https://nodejs.org/en/about/previous-releases). Node 24 is supported until April 2028.
- Download two or three PDFs from the live site to make sure they open.
- Ask the new batch for their maps.
