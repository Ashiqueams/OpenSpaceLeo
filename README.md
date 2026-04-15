# LEOnardo

## Background info

In this project, we will use visualization techniques to explore and characterize objects in low-earth orbit (LEO). Using Two-Line Element (TLE) datasets from CelesTrak, we will render satellite subgroups in OpenSpace, a real-time 3D space visualization platform, to visualize their spatial and orbital structure. Additionally, we will extract their attributes and create comparative plots to analyze differences between satellite categories. In our approach, we aim to provide accessible spatial and statistical insight into the composition of LEO objects.

The high-level objective for the project is to characterize and provide a taxonomy of what the surrounding space of Earth (LEO) looks like. On our dataset website (Celestrak), there are 6 major groups of satellites. These are; Special-Interest Satellites, Weather & Earth Resources Satellites, Communications Satellites, Navigation Satellites, Scientific Satellites, and Miscellaneous Satellites. We took a number of data-sets for each of these groups, modified their datasets to be OpenSpace compatible (TLE format), and viewed them in OpenSpace. Within OpenSpace, you can show and hide different attributes of a data-set from our understanding. We visualized all datasets from each subgroup within OpenSpace one at a time, as well as all together, each by different color. 

A video recording of the satellite groups using this implementation can be viewed here:
https://drive.google.com/file/d/156wt-xeRpMG5hA0rCjXyyCYJdzkyhijd

## Data

We will be using data from https://celestrak.org/NORAD/elements/. Specifically, we will be using two-line element datasets (TLE), a data encoding of orbital elements around the earth for a given point in time. All TLE data in the data folder was gathered on March 2nd, 2026 at 3:50 MST. In our asset files, the TLE data from Celestrak is updated every 24 hours using URL synchronization.


## Install + Setup

1. Download and extract the OpenSpace software, found at https://www.openspaceproject.com. Our project used the latest version at the time, Version 0.21.3.
2. Clone our repository onto the host machine.
3. Navigate to `OpenSpace/data/assets` and create a folder named `custom`.
4. Copy `satellite_colors.assets` into the custom folder.
5. Copy the `multi_color` and `solid_color` folders into the `custom` folder.
6. Go back to the root folder and navigate to `/user/data/profiles`.
7. Copy `default_all_multi_color.profile` and `default_all_solid_colors.profile` into the profile folder.
8. Go back to the root folder and navigate to `bin/OpenSpace.exe` to launch the application.
9. Click the "Choose Profile" drop down menu, select the desired profile, and press "Start". Everything should load fine. If not,  there is possibly a pathing issue, the URL is no longer supported, or some other error. Read the console log in the terminal to find out. (Hint: To create your own profile, duplicate the default profile then edit it to add your own custom assets from the custom folder).
10. To show the satellites, click the "Scene" button at the bottom left corner. From there, select `Solar System/Planets/Earth/Satellites/custom` and toggle the satellites you would like to view.


## Sources

- https://docs.openspaceproject.com/latest/profiles/index.html
- https://docs.openspaceproject.com/latest/contribute/development/structure/index.html
- https://docs.openspaceproject.com/latest/reference/asset-components/Renderable/RenderableOrbitalKepler.html
- https://celestrak.org/NORAD/elements/
- https://www.youtube.com/watch?v=NyS4l8RGFjk
- https://www.geeksforgeeks.org
- https://docs.python.org
- https://pandas.pydata.org/docs
