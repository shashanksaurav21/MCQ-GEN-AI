from setuptools import setup, find_packages

setup(
    name='mcq-gen-ai',
    version='0.1.0',
    author='Shashank',
    description='A tool to generate multiple-choice questions using AI.',
    install_requires=['openai','langchain','streamlit','python-dotenv','PyPDF2'],
    packages=find_packages(),
)