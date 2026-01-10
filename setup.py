"""Setup script for NebulaOSINT."""

from pathlib import Path

from setuptools import find_packages, setup

# Read the README file
readme_file = Path(__file__).parent / "README.md"
long_description = (
    readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""
)

# Read requirements
requirements_file = Path(__file__).parent / "requirements.txt"
requirements = []
if requirements_file.exists():
    requirements = [
        line.strip()
        for line in requirements_file.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]

setup(
    name="nebula-osint",
    version="1.0.0",
    author="Ismail Tasdelen",
    author_email="ismailtasdelen@gmail.com",
    description="Advanced OSINT Tool for Username Reconnaissance",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ismailtsdln/NebulaOSINT",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Information Technology",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "Topic :: Security",
        "Topic :: Internet :: WWW/HTTP",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Natural Language :: English",
    ],
    python_requires=">=3.10",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "nebula=nebula.cli.main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "nebula": ["../data/*.json"],
    },
    keywords=[
        "osint",
        "username",
        "reconnaissance",
        "security",
        "investigation",
        "social-media",
        "information-gathering",
        "cybersecurity",
        "intelligence",
        "search",
    ],
    project_urls={
        "Bug Reports": "https://github.com/ismailtsdln/NebulaOSINT/issues",
        "Source": "https://github.com/ismailtsdln/NebulaOSINT",
        "Documentation": "https://github.com/ismailtsdln/NebulaOSINT/tree/main/docs",
    },
)
