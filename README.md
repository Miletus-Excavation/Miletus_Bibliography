# The Miletus Bibliography	<a href='https://www.miletgrabung.uni-hamburg.de/material/bibliographie.html'><img src='data/figures/milet-logo-tr.png' align="right" height="150" /></a>

<!-- badges: start -->
[![latest release](https://img.shields.io/github/v/release/Miletus-Excavation/Miletus_Bibliography?label=latest%20release)](https://github.com/Miletus-Excavation/Miletus_Bibliography/releases/latest)
[![Miletus Bibliography Pipeline](https://github.com/Miletus-Excavation/Miletus_Bibliography/actions/workflows/bibliography-pipeline.yaml/badge.svg)](https://github.com/Miletus-Excavation/Miletus_Bibliography/actions/workflows/bibliography-pipeline.yaml)
<!-- badges: end -->

# README
This repository contains the code to format the Miletus Bibliography from Zotero-Exports to the formats used on the [Miletus Excavation Website](https://www.miletgrabung.uni-hamburg.de/en/material/bibliographie.html) along with the LaTeX-files used to publish the Bibliography as pdf-files. 

# Updates

All bibliography files and their PDF exports are updated automatically on the first day of each month from the state of the [Zotero group library](https://www.zotero.org/groups/4475959/milet_bibliography) at that time.

# The Miletus Bibliography

The Miletus Bibliography aims to provide a complete overview of the publications of the Miletus excavation as well as those that deal significantly with the ancient polis of Miletus and its history and archaeology.

![Publications in the Miletus Bibliography by Year](out/figures/mil-pubs-by-year-type.png "Publications in the Miletus Bibliography by Year")

The bibliography is edited and managed in a [publicly accessible Zotero group library](https://www.zotero.org/groups/4475959/milet_bibliography). By joining the group, anyone has access to a synchronized version of the bibliography via their Zotero client. For those that prefer other literature management software, the website of the Miletus Excavation offers exports of the bibliography in various formats as downloads, namely: [BibLaTeX](https://github.com/Miletus-Excavation/Miletus_Bibliography/releases/latest/download/Milet_Bibliography_BibLaTeX.bib), [BibTeX](https://github.com/Miletus-Excavation/Miletus_Bibliography/releases/latest/download/Milet_Bibliography_BibTeX.bib), [CSV](https://github.com/Miletus-Excavation/Miletus_Bibliography/releases/latest/download/Milet_Bibliography_CSV.csv), [RIS](https://github.com/Miletus-Excavation/Miletus_Bibliography/releases/latest/download/Milet_Bibliography_RIS.ris). These should cover the option to import into any literature management software.

A searchable online-version of the bibliography is available on the [homepage of the Miletus Excavation](https://www.miletgrabung.uni-hamburg.de/material/bibliographie.html) as well. It is selectable by keyword, author, year of publication and series or journal. Please note: this list may take few seconds to load. For those who prefer the bibliography in PDF-format, three different versions are provided alongside all the above: 

* [Milet-Bibliographie, by keyword (PDF)](https://github.com/Miletus-Excavation/Miletus_Bibliography/releases/latest/download/milet-bibliographie-by-tag-pdf.pdf)
    This is an export of the Bibliography ordered according to the [System of Keywords](https://www.miletgrabung.uni-hamburg.de/en/material/bibliographie/bib-tags.html).
* [Milet-Bibliographie, chronological (PDF)](https://github.com/Miletus-Excavation/Miletus_Bibliography/releases/latest/download/milet-bibliographie-by-year-pdf.pdf)
    Chronologically ordered, with a section on each year in which publications exist. 
* [Milet-Bibliographie, by author (PDF)](https://github.com/Miletus-Excavation/Miletus_Bibliography/releases/latest/download/milet-bibliographie-by-author-pdf.pdf)
   This version contains a section on each primary or contributing author sorted alphabetically by last name. The section of each author contains all the works this person has contributed to. 

The references in these files are in accordance with the citation guidelines of the [German Archaeological Institute](https://www.dainst.org/publikationen/publizieren-beim-dai/richtlinien). The BibTeX-citation style used for the exports was developed by [Lukas Bossert](http://lukascbossert.github.io/biblatex-archaeologie/). A citation style for Zotero that follows the same rules can be found in the [Zotero Style Repository](https://www.zotero.org/styles) or directly downloaded from there [via this link](https://www.zotero.org/styles/deutsches-archaologisches-institut). 


# History and Contributors
The bibliography has been offered as a [PDF version for download](https://doi.org/10.25592/uhhfdm.8678) for many years by [Sabine Huy](https://orcid.org/0000-0001-7401-3662) in the course of her work at the Miletus Archive at the *Ruhr-Universität Bochum* and later the *Universität Hamburg*. With the collaboration of Caitlin Bamford, Marieke Bohn and Silas Munnecke, the list was converted into a [database version](https://www.zotero.org/groups/4475959/milet_bibliography) as of 2022 and was been maintained by [Lisa Steinmann](https://orcid.org/0000-0002-2215-1243), who is the author of the automated pipeline, until 2024. Since then, [Fabian Sliwka](https://orcid.org/0000-0002-1572-9537) is responsible for editing the bibliography. Individual contributors continue to improve and add entries in the Zotero group.  


## Context
The scripts and LaTeX-files were produced during my work for the [Miletus Excavation](https://www.miletgrabung.uni-hamburg.de/) in the course of the DFG/ANR-funded project ["Life Forms in the Megapolis: Miletus in the Longue Durée"](https://www.kulturwissenschaften.uni-hamburg.de/ka/forschung/lebensformen-megapolis.html). 


# Development and Usage

Start by setting up the virtual environment with python:

```python 
python3 -m venv venv
source venv/bin/activate
```

Install the required libraries: 

```
pip install -r requirements.txt
```

You can run the whole python pipeline from `main.py`: 

```
python3 -m main
```

Or check each submodule: 

```
python3 -m src.zotero_client
python3 -m src.bibliography_client
python3 -m src.tag_client
python3 -m src.data_checker
python3 -m src.figure_builder
python3 -m src.latex_generator
```

There are some dependencies, where modules need the output of other modules. This should be clear from the "Example usage" sections. 

## Citation Keys
Zotero automatically adds citation keys (for use in e.g. LaTeX) to each item. This change was added by Zotero in 2025/2026. However, automatically generated citation keys may be ugly and not nice for people who use the `.bib`-files. Please check once in a while that they all say something like "AuthorYearShortTitle" - the format is not important anymore. But `zotero-item-1234` is not very readable.

The data checker warns if citation keys are missing, and their existence is **essential** for this pipeline. I do not know how they could be missing at all, but suspect that is may happen with older versions of Zotero. 

## Adding new Tags
The pipeline handles tags flexible, but needs a guideline for their order / system. If you want to add a new tag to the bibliography, several things have to be updated: 

- The tag needs to be added to the file `data/tags/tags_sys.csv`. (One danger there is that this is a semicolon-separated file. If this is ever changed, the delimiter in `src/tag_client.py` will need to be changed. Take great care when editing this file, and follow its current structure. **Never edit this file with Excel. It will most likely not be good.**
- The tag can be added to Zotero by just typing the new name of the new tag. Look at the existing ones. It should always be `Gruppe`-`Untergruppe_1`-`Untergruppe_2` `DE`), with a space between the numerical groups (if any more than the first exist) and the German label. 
- The [page on the UHH website](https://www.miletgrabung.uni-hamburg.de/material/bibliographie/bib-tags.html) needs to be updated in all languages. (That does not affect the bibliography pipeline here.)

The two first are a **must**. Otherwise it won't appear in the PDFs. 

## Transliteration
All items that contain non-latin characters are transliterated (`src/language_services.py`). Turkish and German characters ("ığäüöçşßİĞÄÜÖÇŞ") are always preserved. There is also a custom Turkish sort key in the same module. The current implementation is very aggressive on transliteration.


# Tools
Some of the code has been ported from R to python using Qwen 3 Coder along my mental model of the project. I made this transparent in the commit messages. Generally, all commits / changes are human-made if not stated otherwise. 
