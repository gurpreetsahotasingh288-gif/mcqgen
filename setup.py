from setuptools import find_packages,setup
setup(
    name='mcqgenerator',
    version='0.0.1',
    author='Gurpreet singh',
    author_email='gurpreetsahotasingh288@gmail.com',
    install_requires=["google-genai","langchain","streamlit","python_dotenv","PyPDF2"]
    packages=find_packages()
)
