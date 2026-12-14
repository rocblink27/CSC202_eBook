# Course Notes – Quarto eBook

This repository contains the source files for the Course Notes eBook. Quarto converts the source files into a website, PDF, and EPUB.

## 1. Quarto Installation

Quarto is the publishing tool used to build the eBook. Install it on your computer to preview, edit, and render the book.

**Install Quarto:**

- Download the installer from [quarto.org](https://quarto.org/) under *Get Started*.
- Alternatively, install using PowerShell:

```powershell
winget install --id Posit.Quarto
```

Close and reopen the terminal after installation. Verify the installation:

```powershell
quarto --version
```

**What Quarto provides:**

- `quarto preview` – Opens the book in a browser and automatically updates as you edit.
- `quarto render` – Builds all configured output formats.
- Quarto includes Pandoc and Typst, so separate installations are not required for the normal eBook workflow.

## 2. Common Quarto Commands

Run these commands from the repository's root folder.

| Command | Purpose |
|---|---|
| `quarto preview` | Preview the book locally in a browser. |
| `quarto render` | Build all configured output formats. |
| `quarto publish gh-pages` | Perform the initial GitHub Pages publication. |

**GitHub Pages publishing:**

1. Run `quarto publish gh-pages` for the initial publication. This creates the `gh-pages` branch.
2. Subsequent changes can be published through the repository's configured GitHub Actions workflow when changes are pushed to `main`.

## 3. Converting Word Documents to Markdown

Pandoc converts Word documents (`.docx`) into Markdown (`.md`). This is useful when converting existing course notes into Quarto source files.

Quarto bundles Pandoc, so a separate installation is not necessary.

**Convert a Word document using Quarto's bundled Pandoc:**

```powershell
quarto pandoc notes.docx -t markdown --extract-media=. -o notes.md
```

Alternatively, install standalone Pandoc:

- Download from [pandoc.org](https://pandoc.org/).
- Or install using PowerShell:

```powershell
winget install --id JohnMacFarlane.Pandoc
```

After installation, close and reopen the terminal.

**Standalone Pandoc command:**

```powershell
pandoc notes.docx -t markdown --extract-media=media -o notes.md
```

Either PowerShell or Command Prompt (cmd) can be used. Open the terminal in the folder containing the Word document, or navigate there using `cd`.

### Understanding the Pandoc command

| Argument | Purpose |
|---|---|
| `notes.docx` | Input Word document. Pandoc determines the input format from the file extension. |
| `-t markdown` | Specifies Markdown as the output format. |
| `--extract-media=.` | Extracts embedded images and other media into the specified directory and updates the Markdown references. |
| `-o notes.md` | Specifies the output filename. Without this option, the result is printed to the terminal. |

**Important:** `--extract-media` uses two dashes. The `-t` and `-o` options use one dash.

The extraction directory can be changed. For example, `--extract-media=media` places extracted images in a folder named `media`.

## 4. Splitting a Markdown Document into Chapters

After converting a Word document, the resulting Markdown file may contain the entire book in one file. For easier maintenance, split it into individual Quarto chapter files.

The following procedure assumes that:

- The converted document is named `notes.md`.
- Each chapter begins with a level-one Markdown heading (`# Heading`).
- The original document has already been converted to Markdown.

### Step 1: Preserve the original

Keep `notes.md` untouched as the original baseline.

Before making changes, either:

- Commit the original file to Git, or
- Make a backup copy.

This provides a reference if anything goes wrong during the chapter extraction process.

### Step 2: Identify chapter headings

Open PowerShell in the folder containing `notes.md` and run:

```powershell
Select-String -Path notes.md -Pattern '^# ' |
    ForEach-Object { "$($_.LineNumber): $($_.Line)" }
```

This lists every line beginning with `# ` along with its line number.

These are the potential top-level chapter headings.

**Note:** Occasionally, a line beginning with `# ` inside a code block may appear in the results. Ignore these entries; they are code comments, not chapter headings.

Save or review the resulting list before proceeding.

### Step 3: Create the chapters folder

Create a folder named `chapters` in the repository's root directory.

```text
Course Notes/
├── notes.md
├── chapters/
└── ...
```

### Step 4: Create individual chapter files

Create one `.qmd` file for each chapter identified in Step 2.

Use the following naming convention:

- Two-digit sequence number.
- Short, descriptive chapter name.
- Lowercase letters.
- Words separated by hyphens.

For example:

```text
chapters/
├── 01-number-systems.qmd
├── 02-data-representation.qmd
├── 03-computer-architecture.qmd
└── ...
```

For each chapter:

1. Locate its `# Heading` line in `notes.md`.
2. Select everything from that heading through the line immediately before the next chapter's `# Heading`.
3. Cut the selected content from `notes.md`.
4. Paste it into the corresponding `.qmd` file.

Continue until all chapters have been extracted.

The numeric prefixes make files easier to identify and organize. The actual book order will be defined later in `_quarto.yml`, not by the filenames.

### Step 5: Handle content before the first chapter

Review the content appearing before the first level-one heading.

If it contains introductory material that should appear in the book, place it in `index.qmd` in the repository's root directory.

If it contains only a title page or table of contents imported from Word, it can be omitted for now. Quarto generates its own table of contents.

### Step 6: Review the results

After splitting the document:

- Confirm that every expected chapter has its own `.qmd` file.
- Check that the chapter content has been transferred completely.
- Confirm that no content was accidentally duplicated or omitted.
- Verify that the original `notes.md` backup remains available.

**Do not fix image paths or clean up formatting during this step.** Those tasks will be handled separately after the chapters have been extracted. Keeping the changes separate makes them easier to review and troubleshoot in Git.

## 5. Initial Repository Structure

After the conversion and chapter-splitting process, the repository should have a structure similar to:

```text
Course Notes/
├── _quarto.yml
├── index.qmd
├── notes.md
├── chapters/
│   ├── 01-number-systems.qmd
│   ├── 02-data-representation.qmd
│   ├── 03-computer-architecture.qmd
│   └── ...
├── media/
│   └── ...
└── ...
```

The `notes.md` file is retained as the original converted document. The individual `.qmd` files become the source files used to build the Quarto eBook.


## 6. Publishing to GitHub Pages

The eBook is published to GitHub Pages using a dedicated `gh-pages` branch managed by Quarto.

### Prerequisites

- **Repository visibility:** Ensure the GitHub repository is **Public** (free GitHub accounts do not support GitHub Pages on private repositories).
- **Clean configuration:** Verify that `_quarto.yml` does not specify a custom `output-dir` (such as `docs`); Quarto should render to its default output directory.

### Step 1: Initial Publication

Open PowerShell in the repository's root folder and run:

```powershell
quarto publish gh-pages
```

When prompted by Quarto:

1. Confirm the GitHub account and repository details.
2. Allow Quarto to render the eBook and create the `gh-pages` branch.
3. Wait for Quarto to push the rendered files and automatically update the repository's GitHub Pages settings.

This command also generates or updates a `_publish.yml` file in the repository root. Commit this file to `main`.

### Step 2: Verify the Live Site

1. Open the repository on GitHub and navigate to **Settings > Pages**.
2. Confirm that **Source** is set to **Deploy from a branch** and **Branch** is set to **`gh-pages`** / **`/ (root)`**.
3. Wait 1–3 minutes for deployment to finish, then open the published URL shown at the top of the **Pages** settings page (`https://<username>.github.io/<repository-name>/`).

### Step 3: Publishing Updates

- **Manual updates:** Run `quarto publish gh-pages` locally whenever changes are ready to go live.
- **Automated updates (GitHub Actions):** If a GitHub Actions workflow is configured in `.github/workflows/`, pushing changes to the `main` branch automatically renders and deploys updates to `gh-pages`. Ensure workflow permissions are enabled under **Settings > Actions > General > Workflow permissions** (**Read and write permissions**).

## Workflow Summary

1. Install Quarto.
2. Convert the original Word document to Markdown using Pandoc.
3. Preserve the original Markdown file.
4. Identify chapter headings.
5. Split the Markdown document into individual `.qmd` files.
6. Handle introductory content in `index.qmd`.
7. Fix image paths and clean up formatting.
8. Configure the book structure in `_quarto.yml`.
9. Preview and render the eBook.
10. Publish using GitHub Pages.