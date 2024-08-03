# Segmentation probability visualisation

This script processes lists of ranges (value pairs each defining a range in a frame sequence) to show how different input *features* have an effect in the probability of a 'transition event' between two successive segments.

---

## Concept

The idea is to plot a list of value pairs from the input JSON file `figure A`. Then, generate a normal distribution curve between those values `figure B`. I favored Kernel density estimation (kde) plots in the past because I want the area below the curve to be the same across all curves, regardless of the range size.

![images/tuples-normal.drawio.png](doc/images/plotl_tuples-normal.drawio.png)

---

The script should display a plot for each of the *features* (the INPUT files each represent the ranges for a different feature), stacked on each other `figure C` (possibly with some overlap like the [seaborn 'ridgeplot' overlapping densitites](https://seaborn.pydata.org/examples/kde_ridgeplot.html)).

---

An additional parameter `figure D` would add a *weight* (0. <> 1.) to each of the plots, so that they can be programatically reduced:

> weight 1. = unmodified y values
> 
> weight 0.5 = area under the curve is 50% smaller
> 
> weight 0. = area is zero (flat plot)
> 
> etc.

Finally, all the (weighted) values generated for each plot should be combined in a black *resulting plot*, Above or below the other ones `figure E`.

---

## Quick Start

After cloning the git repository,
you may want to create a virtual environment:

```shell
# Create VENV in folder 'venv', which is ignored by .gitignore
python3 -m venv ./.venv

# Install needed packages recursively
pip install -r requirements.txt

# Activate the virtual environment
source .venv/bin/activate
```

In order to run the main script, just run:

```shell
python PLOT.py
```

Open questions:

- multiplication factor

- dealing with heterogeneous `.csv` file names (how to extract the feature names)

---

## Detailed description

The script takes input files (from folder `/INPUT`), which are JSON files with the following general information...

- `['highest_frame']` =  Total number of frames in series

- `['length_seconds']` = Duration of the series in seconds

- `['framerate']` = Estimated frames per second, needed to convert frames into seconds

...as well as a list of integer pairs which define ranges in the sequence (see figure **A** below).

- `['tuples']` = List of value pairs.

> E.g. Value pair `(94, 209)` describes the range between frames 94 and 209 in the series.

The main script (`PLOT.py`) should read the input JSON file(s), convert frames into seconds and store the list of value pairs from each input file as a separate list.

> `input_file_A` --> list `A`: [(pair1), (pair2)... etc.]
> 
> `input_file_B` --> list `B`: [(pair1), (pair2)... etc.]
> 
> ... etc.
> 
> `[featlist]` = list with all the sublists.

Then it would feed the the `featlist` to the script `json_write.py`, together with global and additional variables and additional parameters.

This script (`json_write.py`) writes yet another JSON file, which includes lists of value pairs in seconds (one list per feature/input file) and store it in the `OUTPUT/` file.

The script `generate_csv.py` then uses this newly created JSON file to generate the values for the plots, one `.csv` file per each *feature* (aka. input file) as well as one encompassing `.csv` where all the others are merged.

Finally, `ridgeplot.py` reads the encompassing `.csv` file and plots the graphic.

---

## Issue tracking

- [Issue:](doc/issues/plotl_issues.md) [False](doc/issues/plotl_issues.md#issue-time-axis-doesnt-match-data)
- [Issue:](doc/issues/plotl_issues.md) [layout changed to tight](doc/issues/plotl_issues.md#issue-layout-has-changed-to-tight)
- [Issue:](doc/issues/plotl_issues.md) [certificate failed](doc/issues/plotl_issues.md#issue-certificate-verify-failed)

---

## References

- General [visualisation examples](https://towardsdatascience.com/8-visualizations-with-python-to-handle-multiple-time-series-data-19b5b2e66dd0)

- KDE Estimation [tutorial](https://seaborn.pydata.org/tutorial/distributions.html#tutorial-kde) and [seaborn kde tutorial](https://seaborn.pydata.org/generated/seaborn.kdeplot.html)

---

## IMPROVEMENTS

Since the names for features is not that large, when letting the user determine the identifying string for the feature (based on either the JSON file or the file name) one could:

- offer already the concatenated string on the 'custom string' field

- If the --already concatenated-- string matches a list of predetermined feature identifiers, just go with it and don't bother the user!