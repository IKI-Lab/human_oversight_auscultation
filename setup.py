from setuptools import find_packages, setup

setup(
    name="human_oversight_auscultation",
    version="0.1.0",
    description="Human Oversight in Digital Auscultation",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
)
