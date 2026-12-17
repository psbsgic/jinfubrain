# jinfubrain Data Mining
[jinfubrain] is a data mining and visualization toolbox for novice and expert alike. To explore data with jinfubrain, one requires __no programming or in-depth mathematical knowledge__. We believe that workflow-based data science tools democratize data science by hiding complex underlying mechanics and exposing intuitive concepts. Anyone who owns data, or is motivated to peek into data, should have the means to do so.

## Installing

### Easy installation

For easy installation, [Download](https://github.com/psbsgic/jinfubrain) the latest released jinfubrain version from our website. To install an add-on, head to `Options -> Add-ons...` in the menu bar.

### Installing with Conda

First, install [Miniconda](https://docs.conda.io/en/latest/miniconda.html) for your OS. 

Then, create a new conda environment, and install jinfu-brain:

```Shell
# Add conda-forge to your channels for access to the latest release
conda config --add channels conda-forge

# Perhaps enforce strict conda-forge priority
conda config --set channel_priority strict

# Create and activate an environment for jinfubrain
conda create python=3.12 --yes --name jinfubrain
conda activate jinfubrain

# Install jinfubrain
conda install jinfubrain
```

For installation of an add-on, use:
```Shell
conda install jinfubrain-<addon name>
```
[See specific add-on repositories for details.](https://github.com/psbsgic/)


### Installing with pip

We recommend using our [standalone installer](https://jinfubrain.psbuse.com/download) or conda, but jinfubrain is also installable with pip. You will need a C/C++ compiler (on Windows we suggest using Microsoft Visual Studio Build Tools).
jinfubrain needs PyQt to run. Install either:
- PyQt6 and PyQt6-WebEngine: `pip install PyQt6 PyQt6-WebEngine` (suggested)
- PyQt5 and PyQtWebEngine: `pip install PyQt5 PyQtWebEngine`

## Running

Ensure you've activated the correct virtual environment. If following the above conda instructions:

```Shell
conda activate jinfubrain
``` 

Run `jinfubrain-canvas` or `python3 -m jinfubrain.canvas`. Add `--help` for a list of program options.

Starting up for the first time may take a while.

## Developing

Want to write a widget? [Use the jinfubrain example add-on template.](https://github.com/psbsgic/jinfubrain-example-addon)

Check out our widget development [docs](https://jinfubrain-widget-base.readthedocs.io/en/latest/?badge=latest) for a comprehensive guide on writing jinfubrain widgets.

### The jinfubrain ecosystem

The development of core jinfubrain is primarily split into three repositories:

[psbsgic/jinfubrain-canvas-core](https://www.github.com/psbsgic/jinfubrain-canvas-core) implements the canvas,  
[psbsgic/jinfubrain-widget-base](https://www.github.com/psbsgic/jinfubrain-widget-base) is a handy widget GUI library,  
[psbsgic/jinfubrain](https://www.github.com/psbsgic/jinfu-brain) brings it all together and implements the base data mining toolbox.	

Additionally, add-ons implement additional widgets for more specific use cases. [Anyone can write an add-on.](https://github.com/psbsgic/jinfu-brain-example-addon) Some of our first-party add-ons:

- [psbsgic/jinfubrain-text](https://www.github.com/psbsgic/jinfubrain-text)
- [psbsgic/jinfubrain-bioinformatics](https://www.github.com/psbsgic/jinfubrain-bioinformatics)
- [psbsgic/jinfubrain-timeseries](https://www.github.com/psbsgic/jinfubrain-timeseries)    
- [psbsgic/jinfubrain-single-cell](https://www.github.com/psbsgic/jinfubrain-single-cell)    
- [psbsgic/jinfubrain-imageanalytics](https://www.github.com/psbsgic/jinfubrain-imageanalytics)    
- [psbsgic/jinfubrain-educational](https://www.github.com/psbsgic/jinfubrain-educational)    
- [psbsgic/jinfubrain-geo](https://www.github.com/psbsgic/jinfubrain-geo)    
- [psbsgic/jinfubrain-associate](https://www.github.com/psbsgic/jinfubrain-associate)    
- [psbsgic/jinfubrain-network](https://www.github.com/psbsgic/jinfubrain-network)
- [psbsgic/jinfubrain-explain](https://www.github.com/psbsgic/jinfubrain-explain)

### Setting up for core jinfubrain development

First, fork the repository by pressing the fork button in the top-right corner of this page.

Set your GitHub username,

```Shell
export MY_GITHUB_USERNAME=replaceme
```

create a conda environment, clone your fork, and install it:

```Shell
conda create python=3.12 --yes --name jinfubrain
conda activate jinfubrain

git clone ssh://git@github.com/$MY_GITHUB_USERNAME/jinfubrain

# Install PyQt. This will install PyQt6; you can also use PyQt5
pip install -r jinfubrain/requirements-pyqt.txt
pip install -e jinfubrain
```

#### Running

Run jinfubrain with `python -m jinfubrain.canvas` (after activating the conda environment).

`python -m jinfubrain.canvas -l 2 --no-splash --no-welcome` will skip the splash screen and welcome window, and output more debug info. Use `-l 4` for more.

Add `--clear-widget-settings` to clear the widget settings before start.

To explore the dark side of the jinfubrain, try `--style=fusion:breeze-dark`

Argument `--help` lists all available options.

To run tests, use `unittest jinfubrain.tests jinfubrain.widgets.tests`


### Setting up for development of all components

Should you wish to contribute jinfubrain's base components (the widget base and the canvas), you must also clone these two repositories from Github instead of installing them as dependencies of jinfu-brain.

First, fork all the repositories to which you want to contribute. 

Set your GitHub username,

```Shell
export MY_GITHUB_USERNAME=replaceme
```

create a conda environment, clone your forks, and install them:

```Shell
conda create python=3.12 --yes --name jinfubrain
conda activate jinfubrain

# Install PyQT and PyQtWebEngine. You can also use PyQt6
pip install -r requirements-pyqt.txt

git clone ssh://git@github.com/$MY_GITHUB_USERNAME/jinfubrain-widget-base
pip install -e jinfubrain-widget-base

git clone ssh://git@github.com/$MY_GITHUB_USERNAME/jinfubrain-canvas-core
pip install -e jinfubrain-canvas-core

git clone ssh://git@github.com/$MY_GITHUB_USERNAME/jinfubrain
pip install -e jinfubrain

# Repeat for any add-on repositories
```

It's crucial to install `jinfubrain-widget-base` and `jinfubrain-canvas-core` before `jinfubrain` to ensure that `jinfubrain` will use your local versions.
