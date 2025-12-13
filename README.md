Line Mapping and Bug-Trace Tool (COMP-3110)

This repository contains a Python-based tool developed for the COMP-3110 Software Analytics course
at the University of Windsor. The tool tracks how individual lines of source code change between
different versions of files and includes an optional feature for identifying potential bug-
introducing changes.


Features

- Line Mapping (Old → New):
  Maps each line in an old file version to its corresponding line in a new version.
  Deleted or unmatched lines are mapped to -1.

- Bug-Introducing Change Detection (Bonus):
  Given three sequential revisions of a file, the tool identifies which earlier lines
  may have introduced a bug that was later fixed.

- Evaluation Datasets:
  - Instructor-provided Java dataset
  - Student-created dataset with 30 file pairs (Python, Java, C)


Project Structure

.
├── LineMappingAlgorithm.py
├── EvaluationDataset/
├── NewDataset/
├── BugtestDataset/
├── README.txt
└── .gitignore


How to Run


1. Normal Line Mapping Mode

Command format:
python LineMappingAlgorithm.py old1 new1 old2 new2 ... oldN newN

Example:
python LineMappingAlgorithm.py EvaluationDataset/ArrayReference_1.java EvaluationDataset/ArrayReference_2.java

Output format:
1 -> 1
2 -> 2
3 -> -1
4 -> 5

(Line numbers are 1-based; -1 indicates deletion.)


2. Bug-Trace Mode (Optional / Bonus)

Command format:
python LineMappingAlgorithm.py --bugtrace rev1 rev2 rev3

Example:
python LineMappingAlgorithm.py --bugtrace BugtestDataset/revision1.java BugtestDataset/revision2.java BugtestDataset/revision3.java


PyCharm Run Configuration

1. Open Run → Edit Configurations
2. Select LineMappingAlgorithm.py
3. Paste arguments into Script Parameters
4. Click Run

Separate configurations were be created for:
- Line mapping mode
- Bug-trace mode


Version Control Notes

The complete project was pushed to GitHub near the end of development after final integration of
datasets, documentation, and evaluation scripts.


Requirements
- Python 3.x
- No external libraries required


Authors

Harjot Bhamra
Liam Keenan
Paul Tenzer

Department of Computer Science
University of Windsor
