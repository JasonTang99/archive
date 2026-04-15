#!/usr/bin/env python3
"""Convert university course notes to Obsidian-compatible Markdown."""

import os
import re
import sys
import subprocess
import tempfile

SRC_BASE = os.path.expanduser("~/h1/Archives/University")
DST_BASE = os.path.expanduser("~/Projects/archive")

# Plain text / extensionless note files
# Format: (src_relative_to_SRC_BASE, dest_folder, page_name)
NOTE_FILES = [
    # === Undergrad Main Notes ===
    ("Courses - Undergrad/AST121/ast221", "Courses - Undergrad/AST121", "AST121 - Notes"),
    ("Courses - Undergrad/CSC209/209", "Courses - Undergrad/CSC209", "CSC209 - Notes"),
    ("Courses - Undergrad/CSC258/258", "Courses - Undergrad/CSC258", "CSC258 - Notes"),
    ("Courses - Undergrad/CSC263/263", "Courses - Undergrad/CSC263", "CSC263 - Notes"),
    ("Courses - Undergrad/CSC311/csc311", "Courses - Undergrad/CSC311", "CSC311 - Notes"),
    ("Courses - Undergrad/CSC320/320", "Courses - Undergrad/CSC320", "CSC320 - Notes"),
    ("Courses - Undergrad/CSC343/csc343", "Courses - Undergrad/CSC343", "CSC343 - Notes"),
    ("Courses - Undergrad/CSC367/csc367", "Courses - Undergrad/CSC367", "CSC367 - Notes"),
    ("Courses - Undergrad/CSC369/csc369", "Courses - Undergrad/CSC369", "CSC369 - Notes"),
    ("Courses - Undergrad/CSC373/csc373", "Courses - Undergrad/CSC373", "CSC373 - Notes"),
    ("Courses - Undergrad/CSC384/csc384", "Courses - Undergrad/CSC384", "CSC384 - Notes"),
    ("Courses - Undergrad/CSC401/csc401", "Courses - Undergrad/CSC401", "CSC401 - Notes"),
    ("Courses - Undergrad/CSC412/csc412", "Courses - Undergrad/CSC412", "CSC412 - Notes"),
    ("Courses - Undergrad/CSC413/csc413", "Courses - Undergrad/CSC413", "CSC413 - Notes"),
    ("Courses - Undergrad/CSC420/csc420", "Courses - Undergrad/CSC420", "CSC420 - Notes"),
    ("Courses - Undergrad/CSC473/csc473", "Courses - Undergrad/CSC473", "CSC473 - Notes"),
    ("Courses - Undergrad/ECE568/ece568", "Courses - Undergrad/ECE568", "ECE568 - Notes"),
    ("Courses - Undergrad/MAT224/mat224", "Courses - Undergrad/MAT224", "MAT224 - Notes"),
    ("Courses - Undergrad/MAT315/mat315", "Courses - Undergrad/MAT315", "MAT315 - Notes"),
    ("Courses - Undergrad/MAT337/mat337", "Courses - Undergrad/MAT337", "MAT337 - Notes"),
    ("Courses - Undergrad/MAT344/mat344", "Courses - Undergrad/MAT344", "MAT344 - Notes"),
    ("Courses - Undergrad/STA238/sta238", "Courses - Undergrad/STA238", "STA238 - Notes"),

    # === Undergrad Secondary Notes ===
    ("Courses - Undergrad/CSC369/369midterm", "Courses - Undergrad/CSC369", "CSC369 - Midterm Review"),
    ("Courses - Undergrad/CSC373/373final", "Courses - Undergrad/CSC373", "CSC373 - Final Review"),
    ("Courses - Undergrad/CSC384/384final", "Courses - Undergrad/CSC384", "CSC384 - Final Review"),
    ("Courses - Undergrad/STA238/sta238_mid", "Courses - Undergrad/STA238", "STA238 - Midterm Review"),
    ("Courses - Undergrad/ECE568/ece568(1)", "Courses - Undergrad/ECE568", "ECE568 - Additional Notes"),
    ("Courses - Undergrad/MAT315/mat315_2", "Courses - Undergrad/MAT315", "MAT315 - Notes Part 2"),
    ("Courses - Undergrad/MAT315/old315", "Courses - Undergrad/MAT315", "MAT315 - Old Notes"),

    # === Reinforcement Learning / Notes folder ===
    ("Courses - Undergrad/Notes/notes", "Courses - Undergrad/Reinforcement Learning", "RL - Notes"),
    ("Courses - Undergrad/Notes/mit_notes", "Courses - Undergrad/Reinforcement Learning", "RL - MIT Notes"),
    ("Courses - Undergrad/Notes/rvl_notes", "Courses - Undergrad/Reinforcement Learning", "RL - RVL Notes"),
    ("Courses - Undergrad/Notes/mat246", "Courses - Undergrad/MAT246", "MAT246 - Notes"),

    # === GRE ===
    ("Courses - Undergrad/GRE/words", "Courses - Undergrad/GRE", "GRE - Vocabulary"),
    ("Courses - Undergrad/GRE/writing", "Courses - Undergrad/GRE", "GRE - Writing Guide"),
    ("Courses - Undergrad/GRE/anki", "Courses - Undergrad/GRE", "GRE - Anki Cards"),
    ("Courses - Undergrad/GRE/examples", "Courses - Undergrad/GRE", "GRE - Examples"),
    ("Courses - Undergrad/GRE/v_diag", "Courses - Undergrad/GRE", "GRE - Verbal Diagnostic"),
    ("Courses - Undergrad/GRE/aaaaaa", "Courses - Undergrad/GRE", "GRE - Practice"),
    ("Courses - Undergrad/GRE/issue_coop_comp", "Courses - Undergrad/GRE", "GRE - Issue Cooperation vs Competition"),
    ("Courses - Undergrad/GRE/issue_expect", "Courses - Undergrad/GRE", "GRE - Issue Expectations"),
    ("Courses - Undergrad/GRE/issue_commit_critical", "Courses - Undergrad/GRE", "GRE - Issue Commitment Critical"),
    ("Courses - Undergrad/GRE/argument_mason_river", "Courses - Undergrad/GRE", "GRE - Argument Mason River"),
    ("Courses - Undergrad/GRE/issue_scandals", "Courses - Undergrad/GRE", "GRE - Issue Scandals"),
    ("Courses - Undergrad/GRE/issue_sci_arts", "Courses - Undergrad/GRE", "GRE - Issue Science vs Arts"),
    ("Courses - Undergrad/GRE/issue_energy", "Courses - Undergrad/GRE", "GRE - Issue Energy"),
    ("Courses - Undergrad/GRE/issue_big", "Courses - Undergrad/GRE", "GRE - Issue Big"),
    ("Courses - Undergrad/GRE/issue_step_down", "Courses - Undergrad/GRE", "GRE - Issue Step Down"),
    ("Courses - Undergrad/GRE/issue_city_support", "Courses - Undergrad/GRE", "GRE - Issue City Support"),
    ("Courses - Undergrad/GRE/issue_dissuade", "Courses - Undergrad/GRE", "GRE - Issue Dissuade"),
    ("Courses - Undergrad/GRE/argument_movie", "Courses - Undergrad/GRE", "GRE - Argument Movie"),
    ("Courses - Undergrad/GRE/issue_cities", "Courses - Undergrad/GRE", "GRE - Issue Cities"),

    # === Grad Plain Text Notes ===
    ("Courses - Grad/CSC2305/lec/lec01", "Courses - Grad/CSC2305", "CSC2305 - Lecture 01"),
    ("Courses - Grad/CSC2305/lec/lec02", "Courses - Grad/CSC2305", "CSC2305 - Lecture 02"),
    ("Courses - Grad/CSC2412/ideas", "Courses - Grad/CSC2412", "CSC2412 - Ideas"),
    ("Courses - Grad/CSC2412/lec01", "Courses - Grad/CSC2412", "CSC2412 - Lecture 01"),
    ("Courses - Grad/CSC2412/lec02", "Courses - Grad/CSC2412", "CSC2412 - Lecture 02"),
    ("Courses - Grad/CSC2501/lecture_notes.txt", "Courses - Grad/CSC2501", "CSC2501 - Notes"),
    ("Courses - Grad/CSC2501/lec19", "Courses - Grad/CSC2501", "CSC2501 - Lecture 19"),
    ("Courses - Grad/CSC2501/lec21", "Courses - Grad/CSC2501", "CSC2501 - Lecture 21"),
    ("Courses - Grad/CSC2501/notes/lec_notes.txt", "Courses - Grad/CSC2501", "CSC2501 - Notes 2"),
    ("Courses - Grad/CSC2501/notes/lec04", "Courses - Grad/CSC2501", "CSC2501 - Lecture 04"),
    ("Courses - Grad/CSC2501/notes/lec05", "Courses - Grad/CSC2501", "CSC2501 - Lecture 05"),
    ("Courses - Grad/CSC2501/notes/lec06", "Courses - Grad/CSC2501", "CSC2501 - Lecture 06"),
    ("Courses - Grad/CSC2501/notes/lec07", "Courses - Grad/CSC2501", "CSC2501 - Lecture 07"),
    ("Courses - Grad/CSC2501/notes/lec08", "Courses - Grad/CSC2501", "CSC2501 - Lecture 08"),
    ("Courses - Grad/CSC2501/notes/lec09", "Courses - Grad/CSC2501", "CSC2501 - Lecture 09"),
    ("Courses - Grad/CSC2501/notes/lec10", "Courses - Grad/CSC2501", "CSC2501 - Lecture 10"),
    ("Courses - Grad/CSC2501/notes/lec11", "Courses - Grad/CSC2501", "CSC2501 - Lecture 11"),
    ("Courses - Grad/CSC2501/notes/lec12", "Courses - Grad/CSC2501", "CSC2501 - Lecture 12"),
    ("Courses - Grad/CSC2501/notes/lec13", "Courses - Grad/CSC2501", "CSC2501 - Lecture 13"),
    ("Courses - Grad/CSC2501/notes/lec14", "Courses - Grad/CSC2501", "CSC2501 - Lecture 14"),
    ("Courses - Grad/CSC2501/notes/lec15", "Courses - Grad/CSC2501", "CSC2501 - Lecture 15"),
    ("Courses - Grad/CSC2501/notes/lec16", "Courses - Grad/CSC2501", "CSC2501 - Lecture 16"),
    ("Courses - Grad/CSC2501/notes/lec17", "Courses - Grad/CSC2501", "CSC2501 - Lecture 17"),
    ("Courses - Grad/CSC2501/notes/lec18", "Courses - Grad/CSC2501", "CSC2501 - Lecture 18"),
    ("Courses - Grad/CSC2501/notes/lec20", "Courses - Grad/CSC2501", "CSC2501 - Lecture 20"),
    ("Courses - Grad/CSC2501/notes/reading1", "Courses - Grad/CSC2501", "CSC2501 - Reading 1"),
    ("Courses - Grad/CSC2501/notes/reading2", "Courses - Grad/CSC2501", "CSC2501 - Reading 2"),
    ("Courses - Grad/CSC2501/notes/reading3", "Courses - Grad/CSC2501", "CSC2501 - Reading 3"),
    ("Courses - Grad/CSC2501/notes/tut1", "Courses - Grad/CSC2501", "CSC2501 - Tutorial 1"),
    ("Courses - Grad/CSC2501/notes/tut2", "Courses - Grad/CSC2501", "CSC2501 - Tutorial 2"),
    ("Courses - Grad/CSC2501/notes/essay1", "Courses - Grad/CSC2501", "CSC2501 - Essay 1 Notes"),
    ("Courses - Grad/CSC2529/lecture_notes/lec01", "Courses - Grad/CSC2529", "CSC2529 - Lecture 01"),
    ("Courses - Grad/CSC2529/lecture_notes/lec02", "Courses - Grad/CSC2529", "CSC2529 - Lecture 02"),
    ("Courses - Grad/CSC2529/lecture_notes/lec03", "Courses - Grad/CSC2529", "CSC2529 - Lecture 03"),
    ("Courses - Grad/CSC2529/lecture_notes/lec04", "Courses - Grad/CSC2529", "CSC2529 - Lecture 04"),
    ("Courses - Grad/CSC2529/lecture_notes/lec05", "Courses - Grad/CSC2529", "CSC2529 - Lecture 05"),
    ("Courses - Grad/CSC2529/lecture_notes/lec06", "Courses - Grad/CSC2529", "CSC2529 - Lecture 06"),
    ("Courses - Grad/CSC2529/lecture_notes/lec07", "Courses - Grad/CSC2529", "CSC2529 - Lecture 07"),
    ("Courses - Grad/CSC2529/lecture_notes/lec_something", "Courses - Grad/CSC2529", "CSC2529 - Lecture Notes Misc"),
    ("Courses - Grad/CSC2626/lec01", "Courses - Grad/CSC2626", "CSC2626 - Lecture 01"),
    ("Courses - Grad/CSC2626/lec02", "Courses - Grad/CSC2626", "CSC2626 - Lecture 02"),
    ("Courses - Grad/CSC2626/lec03", "Courses - Grad/CSC2626", "CSC2626 - Lecture 03"),
    ("Courses - Grad/CSC2626/lec04", "Courses - Grad/CSC2626", "CSC2626 - Lecture 04"),
    ("Courses - Grad/CSC2626/lec06", "Courses - Grad/CSC2626", "CSC2626 - Lecture 06"),
    ("Courses - Grad/CSC2626/Project", "Courses - Grad/CSC2626", "CSC2626 - Project Ideas"),
    ("Courses - Grad/CSC2530/project", "Courses - Grad/CSC2530", "CSC2530 - Project Ideas"),
    ("Courses - Grad/ECE1518/lec01", "Courses - Grad/ECE1518", "ECE1518 - Lecture 01"),
    ("Courses - Grad/MScAC/lec01", "Courses - Grad/MScAC", "MScAC - Lecture 01"),
    ("Courses - Grad/MScAC/lec02.txt", "Courses - Grad/MScAC", "MScAC - Lecture 02"),
    ("Courses - Grad/MScAC/lec_internship", "Courses - Grad/MScAC", "MScAC - Internship Lecture"),
    ("Courses - Grad/MScAC/great_teams", "Courses - Grad/MScAC", "MScAC - Great Teams"),
    ("Courses - Grad/MScAC/groupthink", "Courses - Grad/MScAC", "MScAC - Groupthink"),
    ("Courses - Grad/MScAC/teaching_smart_people_to_learn", "Courses - Grad/MScAC", "MScAC - Teaching Smart People"),
    ("Courses - Grad/MScAC/decision_making_framework", "Courses - Grad/MScAC", "MScAC - Decision Making Framework"),
    ("Courses - Grad/MScAC/presentation_1", "Courses - Grad/MScAC", "MScAC - Presentation 1"),
    ("Courses - Grad/MScAC/presentation_2", "Courses - Grad/MScAC", "MScAC - Presentation 2"),
]

# DOCX files to convert via pandoc
# Format: (list_of_src_relative_paths, dest_folder, page_name)
# Multiple files merged in order with --- separators
DOCX_FILES = [
    # AST121 additional lectures
    (
        ["Courses - Undergrad/AST121/Lec Jan 17.docx",
         "Courses - Undergrad/AST121/Feb 16 notes.docx"],
        "Courses - Undergrad/AST121", "AST121 - Lecture Notes (Additional)"
    ),
    # BIO120
    (
        ["Courses - Undergrad/BIO120/BIO120 Notes.docx",
         "Courses - Undergrad/BIO120/Lec Nov 22.docx",
         "Courses - Undergrad/BIO120/Lec Nov 27.docx",
         "Courses - Undergrad/BIO120/Lec Nov 29.docx",
         "Courses - Undergrad/BIO120/Lec Dec 4.docx",
         "Courses - Undergrad/BIO120/Lec Dec 6.docx"],
        "Courses - Undergrad/BIO120", "BIO120 - Notes"
    ),
    (
        ["Courses - Undergrad/BIO120/BIO120 Midterm.docx"],
        "Courses - Undergrad/BIO120", "BIO120 - Midterm"
    ),
    # BIO130
    (
        ["Courses - Undergrad/BIO130/BIO130 Notes Part 2.docx",
         "Courses - Undergrad/BIO130/Lec Jan 4.docx",
         "Courses - Undergrad/BIO130/Lec Jan 8.docx",
         "Courses - Undergrad/BIO130/Lec Jan 11.docx",
         "Courses - Undergrad/BIO130/Lec Jan 15.docx",
         "Courses - Undergrad/BIO130/Lec Jan 18.docx",
         "Courses - Undergrad/BIO130/Lec Jan 22.docx",
         "Courses - Undergrad/BIO130/Lec Jan 25.docx",
         "Courses - Undergrad/BIO130/Lec Jan 29.docx",
         "Courses - Undergrad/BIO130/Lec Feb 1.docx",
         "Courses - Undergrad/BIO130/Lec Feb 5.docx",
         "Courses - Undergrad/BIO130/Lec Feb 8.docx",
         "Courses - Undergrad/BIO130/Lec Feb 26.docx",
         "Courses - Undergrad/BIO130/Lec March 19.docx",
         "Courses - Undergrad/BIO130/Readings.docx"],
        "Courses - Undergrad/BIO130", "BIO130 - Notes"
    ),
    # CHM136
    (
        ["Courses - Undergrad/CHM136/Lecture Nov 14.docx",
         "Courses - Undergrad/CHM136/Lec Nov 30.docx",
         "Courses - Undergrad/CHM136/lec dec 5.docx",
         "Courses - Undergrad/CHM136/CHM136 Midterm.docx"],
        "Courses - Undergrad/CHM136", "CHM136 - Notes"
    ),
    # CSC148
    (
        ["Courses - Undergrad/CSC148/CSC148 Notes.docx",
         "Courses - Undergrad/CSC148/Midterm 2.docx"],
        "Courses - Undergrad/CSC148", "CSC148 - Notes"
    ),
    # CSC207
    (
        ["Courses - Undergrad/CSC207/CSC207 notes.docx"],
        "Courses - Undergrad/CSC207", "CSC207 - Notes"
    ),
    # CSC236
    (
        ["Courses - Undergrad/CSC236/Lec Oct 4.docx",
         "Courses - Undergrad/CSC236/Lec Oct 22.docx",
         "Courses - Undergrad/CSC236/Lec Oct 24.docx",
         "Courses - Undergrad/CSC236/Midterm #1 Prep.docx"],
        "Courses - Undergrad/CSC236", "CSC236 - Notes"
    ),
    # MAT137 main notes + lectures
    (
        ["Courses - Undergrad/MAT137/Mat 137 notes.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Jan 4.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Jan 10.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Jan 11.docx",
         "Courses - Undergrad/MAT137/Lecture/lec Jan 24.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Jan 25.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Jan 31.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Feb 1.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Feb 4.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Feb 7.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Feb 12.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Feb 26.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Feb 28.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec March 1.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec March 5.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec March 22.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Notes Nov 13.docx",
         "Courses - Undergrad/MAT137/Lecture/Mat 137 Lecture Nov 16.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Nov 23.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Nov 27.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Nov 29.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Nov 30.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Dec 4.docx",
         "Courses - Undergrad/MAT137/Lecture/Lec Dec 6.docx",
         "Courses - Undergrad/MAT137/Lecture/Video Definitions.docx",
         "Courses - Undergrad/MAT137/Lecture/Mean Value Theorem.docx"],
        "Courses - Undergrad/MAT137", "MAT137 - Notes"
    ),
    (
        ["Courses - Undergrad/MAT137/MAT137 Midterm.docx",
         "Courses - Undergrad/MAT137/Lecture/MAT137 Midterm.docx",
         "Courses - Undergrad/MAT137/Lecture/Midterm 2.docx",
         "Courses - Undergrad/MAT137/Lecture/Midterm 4.docx",
         "Courses - Undergrad/MAT137/Final.docx"],
        "Courses - Undergrad/MAT137", "MAT137 - Exam Reviews"
    ),
    # MAT223
    (
        ["Courses - Undergrad/MAT223/Lec Jan 8.docx",
         "Courses - Undergrad/MAT223/Lec Jan 10.docx",
         "Courses - Undergrad/MAT223/Lec Jan 12.docx",
         "Courses - Undergrad/MAT223/Lec Jan 15.docx",
         "Courses - Undergrad/MAT223/Lec Feb 6.docx",
         "Courses - Undergrad/MAT223/Lec Feb 26.docx"],
        "Courses - Undergrad/MAT223", "MAT223 - Notes"
    ),
    # MAT224 additional lectures
    (
        ["Courses - Undergrad/MAT224/Lec Sept 11.docx",
         "Courses - Undergrad/MAT224/Lec Sept 18.docx",
         "Courses - Undergrad/MAT224/Lec Sept 24.docx",
         "Courses - Undergrad/MAT224/Lec Sept 25.docx",
         "Courses - Undergrad/MAT224/Lec Oct 2.docx",
         "Courses - Undergrad/MAT224/Lec Oct 9.docx",
         "Courses - Undergrad/MAT224/Lec Oct 16.docx",
         "Courses - Undergrad/MAT224/Lec Oct 23.docx",
         "Courses - Undergrad/MAT224/Midterm Prep.docx"],
        "Courses - Undergrad/MAT224", "MAT224 - Lecture Notes (Additional)"
    ),
    # MAT235
    (
        ["Courses - Undergrad/Notes/MAT235.docx",
         "Courses - Undergrad/MAT235/Lec Sept 11.docx",
         "Courses - Undergrad/MAT235/Lec Sept 12.docx",
         "Courses - Undergrad/MAT235/Lec Sept 17.docx",
         "Courses - Undergrad/MAT235/Lec Sept 18.docx",
         "Courses - Undergrad/MAT235/Lec Sept 19.docx",
         "Courses - Undergrad/MAT235/Lec Oct 17.docx",
         "Courses - Undergrad/MAT235/Lec Oct 24.docx"],
        "Courses - Undergrad/MAT235", "MAT235 - Notes"
    ),
    # CSC263 additional (docx version from Notes/)
    (
        ["Courses - Undergrad/Notes/263.docx"],
        "Courses - Undergrad/CSC263", "CSC263 - Notes (Additional)"
    ),
    # CSC320 additional (docx version from Notes/)
    (
        ["Courses - Undergrad/Notes/320.docx"],
        "Courses - Undergrad/CSC320", "CSC320 - Notes (Additional)"
    ),
    # STA247
    (
        ["Courses - Undergrad/STA247/sta247.docx",
         "Courses - Undergrad/STA247/Lec Oct 1.docx"],
        "Courses - Undergrad/STA247", "STA247 - Notes"
    ),
    # SII198 reflections
    (
        ["Courses - Undergrad/SII198/SII198 Reflection 1.docx",
         "Courses - Undergrad/SII198/SII199 Reflection 2.docx",
         "Courses - Undergrad/SII198/Reflection 3.docx",
         "Courses - Undergrad/SII198/SII199 Reflection 4.docx",
         "Courses - Undergrad/SII198/Reflection 5.docx"],
        "Courses - Undergrad/SII198", "SII198 - Reflections"
    ),
    # CSC2501 essays
    (
        ["Courses - Grad/CSC2501/2501 - Essay 1 - Could a machine ever use and understand language the way people do_.docx"],
        "Courses - Grad/CSC2501", "CSC2501 - Essay 1"
    ),
    (
        ["Courses - Grad/CSC2501/2501 Essay 2.docx"],
        "Courses - Grad/CSC2501", "CSC2501 - Essay 2"
    ),
    (
        ["Courses - Grad/CSC2501/2501 Essay 3.docx"],
        "Courses - Grad/CSC2501", "CSC2501 - Essay 3"
    ),
    (
        ["Courses - Grad/CSC2501/2501 Essay 4.docx"],
        "Courses - Grad/CSC2501", "CSC2501 - Essay 4"
    ),
    (
        ["Courses - Grad/CSC2501/Essay 5.docx"],
        "Courses - Grad/CSC2501", "CSC2501 - Essay 5"
    ),
]

# Course name mappings for display
COURSE_NAMES = {
    "AST121": "AST121 - Origin and Evolution of the Universe",
    "BIO120": "BIO120 - Adaptation and Biodiversity",
    "BIO130": "BIO130 - Cell and Molecular Biology",
    "CHM136": "CHM136 - Introductory Organic Chemistry",
    "CSC148": "CSC148 - Introduction to Computer Science",
    "CSC165": "CSC165 - Mathematical Expression and Reasoning",
    "CSC207": "CSC207 - Software Design",
    "CSC209": "CSC209 - Software Tools and Systems Programming",
    "CSC236": "CSC236 - Introduction to Theory of Computation",
    "CSC258": "CSC258 - Computer Organization",
    "CSC263": "CSC263 - Data Structures and Analysis",
    "CSC311": "CSC311 - Introduction to Machine Learning",
    "CSC320": "CSC320 - Introduction to Visual Computing",
    "CSC343": "CSC343 - Introduction to Databases",
    "CSC367": "CSC367 - Parallel Programming",
    "CSC369": "CSC369 - Operating Systems",
    "CSC373": "CSC373 - Algorithm Design, Analysis and Complexity",
    "CSC384": "CSC384 - Introduction to Artificial Intelligence",
    "CSC401": "CSC401 - Natural Language Computing",
    "CSC412": "CSC412 - Probabilistic Learning and Reasoning",
    "CSC413": "CSC413 - Neural Networks and Deep Learning",
    "CSC420": "CSC420 - Introduction to Image Understanding",
    "CSC473": "CSC473 - Advanced Algorithm Design",
    "ECE568": "ECE568 - Computer Security",
    "MAT223": "MAT223 - Linear Algebra I",
    "MAT224": "MAT224 - Linear Algebra II",
    "MAT235": "MAT235 - Multivariable Calculus",
    "MAT246": "MAT246 - Concepts in Abstract Mathematics",
    "MAT315": "MAT315 - Introduction to Number Theory",
    "MAT335": "MAT335 - Chaos, Fractals and Dynamics",
    "MAT337": "MAT337 - Introduction to Real Analysis",
    "MAT344": "MAT344 - Introduction to Combinatorics",
    "MAT137": "MAT137 - Calculus with Proofs",
    "STA238": "STA238 - Probability, Statistics and Data Analysis II",
    "STA247": "STA247 - Probability with Computer Applications",
    "SII198": "SII198/SII199 - Science and Society",
    "GRE": "GRE Preparation",
    "Reinforcement Learning": "Reinforcement Learning",
    "CSC2305": "CSC2305 - Numerical Optimization",
    "CSC2412": "CSC2412 - Algorithms for Private Data Analysis",
    "CSC2501": "CSC2501 - Computational Linguistics",
    "CSC2529": "CSC2529 - Computational Imaging",
    "CSC2530": "CSC2530 - Computational Methods for Robotics",
    "CSC2626": "CSC2626 - Imitation Learning for Robotics",
    "ECE1518": "ECE1518 - VLSI Design",
    "MScAC": "MScAC - Applied Computing Program",
}


def convert_plaintext_to_markdown(text, page_name):
    """Convert vim-style plain text notes to Markdown."""
    lines = text.split('\n')
    output = []

    for line in lines:
        stripped = line.strip()

        if not stripped:
            output.append('')
            continue

        # Check indentation - indented lines become list items
        leading_spaces = len(line) - len(line.lstrip())
        if leading_spaces >= 2 and stripped:
            indent_level = leading_spaces // 2
            prefix = '  ' * (indent_level - 1) + '- '
            content = stripped
            if content.startswith('- '):
                content = content[2:]
            elif content.startswith('* '):
                content = content[2:]
            output.append(f'{prefix}{content}')
            continue

        # Detect lecture/tutorial/chapter headers (non-indented)
        header_match = re.match(
            r'^(Lecture|Lec|Tutorial|Tut|Chapter|Ch|Week|Topic|Section|Part)\s*(\d+[\.\d]*)\s*[-:]?\s*(.*)',
            stripped, re.IGNORECASE
        )
        if header_match:
            kind = header_match.group(1)
            num = header_match.group(2)
            title = header_match.group(3).strip()
            if title:
                output.append(f'\n## {kind.title()} {num} - {title}\n')
            else:
                output.append(f'\n## {kind.title()} {num}\n')
            continue

        output.append(stripped)

    return '\n'.join(output)


def add_wikilinks(text, all_page_names, current_page):
    """Add [[wikilinks]] where references to other pages exist."""
    course_to_pages = {}
    for name in all_page_names:
        if name == current_page:
            continue
        parts = name.split(' - ')
        if parts:
            code = parts[0].strip()
            if code not in course_to_pages:
                course_to_pages[code] = []
            course_to_pages[code].append(name)

    def replace_course_ref(match):
        code = match.group(0)
        if code in course_to_pages:
            main_page = None
            for p in course_to_pages[code]:
                if 'Notes' in p and 'Old' not in p and 'Part 2' not in p and 'Additional' not in p:
                    main_page = p
                    break
            if not main_page:
                main_page = course_to_pages[code][0]
            return f'[[{main_page}|{code}]]'
        return code

    current_code = current_page.split(' - ')[0].strip()

    result_lines = []
    for line in text.split('\n'):
        if line.startswith('#'):
            result_lines.append(line)
            continue
        new_line = re.sub(
            r'\b((?:CSC|MAT|STA|ECE|AST|BIO|CHM|ECO)\d{3,4})\b',
            lambda m: replace_course_ref(m) if m.group(1) != current_code else m.group(0),
            line
        )
        result_lines.append(new_line)

    return '\n'.join(result_lines)


def make_frontmatter(page_name, dest_folder):
    """Generate YAML frontmatter."""
    course_code = page_name.split(' - ')[0].strip()
    tags = []
    if "Courses - Undergrad" in dest_folder:
        tags.append("undergrad")
    elif "Courses - Grad" in dest_folder:
        tags.append("grad")
    if any(x in page_name for x in ["Midterm", "Final", "Exam"]):
        tags.append("exam-review")
    elif "Lecture" in page_name:
        tags.append("lecture")
    elif "Notes" in page_name:
        tags.append("notes")
    elif "Essay" in page_name:
        tags.append("essay")
    elif "Reading" in page_name:
        tags.append("reading")
    elif "Tutorial" in page_name:
        tags.append("tutorial")

    return f"""---
course: "{course_code}"
title: "{page_name}"
tags: [{', '.join(tags)}]
---

"""


def convert_docx_to_markdown(src_paths):
    """Convert one or more docx files to markdown using pandoc, merging with separators."""
    parts = []
    for src_path in src_paths:
        if not os.path.exists(src_path):
            continue
        try:
            result = subprocess.run(
                ['pandoc', '-f', 'docx', '-t', 'markdown', '--wrap=none', src_path],
                capture_output=True, text=True, timeout=30
            )
            if result.returncode == 0 and result.stdout.strip():
                # Get filename as section header
                basename = os.path.splitext(os.path.basename(src_path))[0]
                parts.append(f"## {basename}\n\n{result.stdout.strip()}")
        except Exception:
            pass
    return '\n\n---\n\n'.join(parts)


def create_course_index(dest_folder, course_code, pages):
    """Create an index page for each course folder."""
    course_name = COURSE_NAMES.get(course_code, course_code)
    lines = [f"# {course_name}\n", "## Notes\n"]
    for page in sorted(pages):
        lines.append(f"- [[{page}]]")
    lines.append("")
    return '\n'.join(lines)


def main():
    all_page_names = [entry[2] for entry in NOTE_FILES] + [entry[2] for entry in DOCX_FILES]
    folder_pages = {}
    processed = 0
    errors = []

    # --- Process plain text files ---
    print("=== Plain Text Notes ===")
    for src_rel, dest_folder, page_name in NOTE_FILES:
        src_path = os.path.join(SRC_BASE, src_rel)
        dest_dir = os.path.join(DST_BASE, dest_folder)
        dest_path = os.path.join(dest_dir, f"{page_name}.md")

        if dest_folder not in folder_pages:
            folder_pages[dest_folder] = []
        folder_pages[dest_folder].append(page_name)

        if not os.path.exists(src_path):
            errors.append(f"NOT FOUND: {src_path}")
            continue

        try:
            with open(src_path, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
        except Exception as e:
            errors.append(f"READ ERROR: {src_path}: {e}")
            continue

        if not content.strip():
            errors.append(f"EMPTY: {src_path}")
            continue

        md_content = convert_plaintext_to_markdown(content, page_name)
        md_content = add_wikilinks(md_content, all_page_names, page_name)
        final_content = make_frontmatter(page_name, dest_folder) + md_content

        os.makedirs(dest_dir, exist_ok=True)
        with open(dest_path, 'w', encoding='utf-8') as f:
            f.write(final_content)

        processed += 1
        print(f"  OK: {page_name}")

    # --- Process docx files ---
    print("\n=== DOCX Files ===")
    for src_rels, dest_folder, page_name in DOCX_FILES:
        dest_dir = os.path.join(DST_BASE, dest_folder)
        dest_path = os.path.join(dest_dir, f"{page_name}.md")

        if dest_folder not in folder_pages:
            folder_pages[dest_folder] = []
        folder_pages[dest_folder].append(page_name)

        src_paths = [os.path.join(SRC_BASE, r) for r in src_rels]
        existing = [p for p in src_paths if os.path.exists(p)]

        if not existing:
            errors.append(f"NOT FOUND (docx): {src_rels[0]}")
            continue

        md_content = convert_docx_to_markdown(existing)

        if not md_content.strip():
            errors.append(f"EMPTY (docx): {page_name}")
            continue

        md_content = add_wikilinks(md_content, all_page_names, page_name)
        final_content = make_frontmatter(page_name, dest_folder) + md_content

        os.makedirs(dest_dir, exist_ok=True)
        with open(dest_path, 'w', encoding='utf-8') as f:
            f.write(final_content)

        processed += 1
        print(f"  OK: {page_name}")

    # --- Create course index pages ---
    print("\n=== Index Pages ===")
    for folder, pages in folder_pages.items():
        course_code = os.path.basename(folder)
        index_content = create_course_index(folder, course_code, pages)
        index_path = os.path.join(DST_BASE, folder, f"{course_code}.md")
        os.makedirs(os.path.join(DST_BASE, folder), exist_ok=True)
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(index_content)
        print(f"  INDEX: {course_code}")

    # --- Top-level category indexes ---
    for category in ["Courses - Undergrad", "Courses - Grad"]:
        courses_in_cat = set()
        for folder in folder_pages:
            if folder.startswith(category):
                course_code = os.path.basename(folder)
                courses_in_cat.add(course_code)
        if courses_in_cat:
            cat_name = "Undergraduate Courses" if "Undergrad" in category else "Graduate Courses"
            lines = [f"# {cat_name}\n"]
            for code in sorted(courses_in_cat):
                full_name = COURSE_NAMES.get(code, code)
                lines.append(f"- [[{code}|{full_name}]]")
            lines.append("")
            index_path = os.path.join(DST_BASE, category, f"{cat_name}.md")
            os.makedirs(os.path.join(DST_BASE, category), exist_ok=True)
            with open(index_path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(lines))
            print(f"  TOP INDEX: {cat_name}")

    print(f"\nProcessed: {processed}")
    if errors:
        print(f"Errors ({len(errors)}):")
        for e in errors:
            print(f"  {e}")


if __name__ == '__main__':
    main()
