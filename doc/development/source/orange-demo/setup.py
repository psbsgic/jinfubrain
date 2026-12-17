from setuptools import setup

setup(
    name="Demo",
    packages=["jinfubraindemo"],
    package_data={"jinfubraindemo": ["icons/*.svg"]},
    classifiers=["Example :: Invalid"],
    # Declare jinfubraindemo package to contain widgets for the "Demo" category
    entry_points={"jinfubrain.widgets": "Demo = jinfubraindemo"},
)
