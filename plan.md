# Notes Conversion Plan

## Goal
Convert all university course notes from `~/h1/Archives/University/Courses - Undergrad` and `Courses - Grad` into Obsidian-compatible Markdown files in this directory, preserving course folder structure and adding `[[wikilinks]]`.

## Status: COMPLETE

## Source Note Formats
- Extensionless vim files (e.g. `lec01`, `ast221`, `csc311`)
- `.txt` files
- `.docx` files (converted via pandoc)

## Courses Covered

### Undergrad (plain text)
AST121, CSC209, CSC258, CSC263, CSC311, CSC320, CSC343, CSC367, CSC369, CSC373, CSC384, CSC401, CSC412, CSC413, CSC420, CSC473, ECE568, MAT224, MAT315, MAT337, MAT344, STA238, MAT246, GRE, Reinforcement Learning

### Undergrad (docx via pandoc)
AST121 (additional), BIO120, BIO130, CHM136, CSC148, CSC207, CSC236, MAT137, MAT223, MAT224 (additional), MAT235, CSC263 (additional), CSC320 (additional), STA247, SII198

### Grad (plain text)
CSC2305, CSC2412, CSC2501 (notes/ + lec19/21), CSC2529, CSC2626, CSC2530, ECE1518, MScAC

### Grad (docx via pandoc)
CSC2501 (essays 1–5)

## Output Structure
```
Courses - Undergrad/
  AST121/
    AST121 - Notes.md
    AST121 - Lecture Notes (Additional).md
    AST121.md  (index)
  BIO120/
    BIO120 - Notes.md
    ...
  ...
Courses - Grad/
  CSC2412/
    CSC2412 - Lecture 01.md
    ...
  ...
```

## Wikilinks
- Course codes (e.g. `CSC369`, `MAT337`) in body text auto-linked to main notes page for that course
- Each course folder has an index page
- Top-level `Undergraduate Courses.md` and `Graduate Courses.md` index all courses

## Conversion Script
`convert_notes.py` — run with `python3 convert_notes.py`

## Updates

### 2026-04-15
- Initial script already existed with 75 plain-text notes
- Expanded to add:
  - CSC2305 lec01/02
  - CSC2501 notes/ subdirectory (17 lecture files, 3 readings, 2 tutorials, 1 essay notes)
  - CSC2529 lecture_notes/ (7 + misc)
  - All docx files for BIO120/130, MAT137/223/224/235, CHM136, CSC148/207/236, STA247, SII198, CSC2501 essays
- Total: 130 notes + 44 index pages = 176 .md files
- 0 errors
