# State of the Union Speech Analyzer

## Project Overview

The State of the Union Speech Analyzer is a Python command-line program
that reads a plain-text transcript of President John F. Kennedy's
January 11, 1962 State of the Union Address and calculates basic text
statistics.

The program reports: - Total word count - Total character count -
Character count excluding whitespace - Average word length - Sentence
count - Average sentence length - Ten longest unique words - Twenty most
frequent words - A complete word-frequency distribution saved to a
report file

## Files

-   `main.py` --- Python source code.
-   `Kennedy_1962.txt` --- Plain-text speech transcript used as input.
-   `pseudocode.txt` --- Pseudocode describing the program's logic.
-   `analysis_report.txt` --- Generated analysis report.
-   `screenshots/` --- Screenshots showing successful program execution.

## Requirements

-   Python 3.10 or later (the program uses only Python standard-library
    modules).
-   Visual Studio Code or another Python editor is recommended.

## How to Run

1.  Place `main.py` and `Kennedy_1962.txt` in the same project folder.

2.  Open the project folder in Visual Studio Code.

3.  Open a terminal in that folder.

4.  Run:

    ``` powershell
    python main.py
    ```

5.  The program displays the analysis in the terminal and creates or
    updates `analysis_report.txt` in the project folder.

## How It Works

The program reads the speech file using UTF-8 encoding. It extracts
words, normalizes them to lowercase for frequency counting, calculates
word and character statistics, separates sentences using sentence-ending
punctuation, and uses `collections.Counter` to calculate word
frequencies. It sorts unique words by descending length to identify the
ten longest words. The report file contains the statistics, longest
words, and full frequency distribution.

## Input Data

The input is a plain-text copy of the January 11, 1962 State of the
Union Address by President John F. Kennedy. The transcript should
contain the speech itself rather than webpage navigation, menus, or
unrelated website content. Keep the transcript file named exactly
`Kennedy_1962.txt`, including capitalization.

## Notes and Limitations

-   Word counts depend on the exact text included in the input file and
    the program's word-tokenization rules.
-   Sentence counts are estimated by splitting on periods, exclamation
    marks, and question marks. Abbreviations and initials can affect
    this estimate.
-   The ten longest words are unique tokens; repeated occurrences are
    not listed more than once.
-   The program does not remove common words (such as "the" or "and")
    from the frequency results.

## Author

Bryan Ramos Rodriguez

## Course

CSC484 --- \[Confirm course code and section before submission\]

## Instructor

\[Enter instructor name\]

## Submission Checklist

-   [ ] Confirm that `Kennedy_1962.txt` contains the complete speech
    only.
-   [ ] Run `python main.py` and confirm that it completes without
    errors.
-   [ ] Open `analysis_report.txt` and check that it was generated.
-   [ ] Add clear screenshots to the `screenshots/` folder.
-   [ ] Add the final GitHub repository URL to the Word submission.
-   [ ] Include `main.py`, `Kennedy_1962.txt`, `pseudocode.txt`,
    `README.md`, `analysis_report.txt`, and screenshots in the project
    ZIP.
