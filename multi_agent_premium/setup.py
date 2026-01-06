"""
Multi-Agent Content Orchestrator
Professional setup script
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="multi-agent-orchestrator",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Professional multi-agent system for automated content creation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/multi-agent-orchestrator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "anthropic>=0.40.0",
    ],
    extras_require={
        "openai": ["openai>=1.12.0"],
        "gemini": ["google-generativeai>=0.3.0"],
        "full": [
            "openai>=1.12.0",
            "google-generativeai>=0.3.0",
            "python-dotenv>=1.0.0",
        ],
        "dev": [
            "pytest>=7.4.0",
            "black>=24.0.0",
            "flake8>=7.0.0",
            "mypy>=1.8.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "multi-agent=examples.demo:main",
        ],
    },
)
