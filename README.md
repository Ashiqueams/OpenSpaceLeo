# LEOnardo

Link to data upload: https://docs.google.com/spreadsheets/d/13cclmgTJm6dhPsL8i6CjsprKQUDN9n02LM1l6EXHAdg/edit?usp=sharing

## Background info

In this project, we will use visualization techniques to explore and characterize objects in low-earth orbit (LEO). Using Two-Line Element (TLE) datasets from CelesTrak, we will render satellite subgroups in OpenSpace, a real-time 3D space visualization platform, to visualize their spatial and orbital structure. Additionally, we will extract their attributes and create comparative plots such as heatmaps, histograms, and stacked line charts to analyze differences between satellite categories. In our approach, we aim to provide accessible spatial and statistical insight into the composition of LEO objects.

The high-level objective for the project is to characterize and provide a taxonomy of what the surrounding space of Earth (LEO) looks like. We decided that this can be achieved in 2 sub-goals/objectives. These are broken down in the following sections.

## Objectives

Sub-objective 1: On our dataset website, there are 6 major groups of satellites. These are; Special-Interest Satellites, Weather & Earth Resources Satellites, Communications Satellites, Navigation Satellites, Scientific Satellites, and Miscellaneous Satellites. We hope to take a number of data-sets for each of these groups, modify their datasets to be OpenSpace compatible (TLE format), and look at them in OpenSpace. Within OpenSpace, you can show and hide different attributes of a data-set from our understanding. We plan on visualizing all datasets from each subgroup within OpenSpace one at a time, as well as all together, each by different color. 

Sub-objective 2: For the second objective we would like to use the InfoVis space, and characterize the various attributes of each satellite subgroup with a few main plots. These include; heatmaps, histograms, and stacked lineplots. 

## Data

We will be using data from https://celestrak.org/NORAD/elements/ and space-track.org. Specifically, we will be using two-line element datasets (TLE), a data encoding of orbital elements around the earth for a given point in time. All TLE data was gathered on March 2nd, 2026 at 3:50 MST.

## Project Schedule

### February 24th through March 6th

We plan to clean the TLE datasets for the major satellite groups and debris related categories. 

### March 16th-23rd

We will be converting the data to make it compatible with OpenSpace. We would like to load and visualize each dataset correctly before combining them into one. We will also decide on a color scheme and visual encoding for each subgroup. 

### March 23rd to April 2nd

We will move to the InfoVis portion of this project. We will extract some key orbital attributes and build plots that help us to compare the subgroups. 

### April 2nd-16th

We will integrate both parts of the project into a presentation. We will also review our visualizations for readability and consistency to ensure the final project delivers both technical and broader insight.

#### Sources

https://docs.openspaceproject.com/latest/profiles/index.html
https://docs.openspaceproject.com/latest/contribute/development/structure/index.html
https://www.youtube.com/watch?v=NyS4l8RGFjk
https://www.geeksforgeeks.org
https://docs.python.org
https://pandas.pydata.org/docs
