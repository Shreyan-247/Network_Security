from setuptools import find_packages,setup
from typing import List

def get_requirements()->List:
    requirement_lst:List[str]=[]
    try:
        with open("requirements.txt","r") as fp :
            lines=fp.readlines()
            for line in lines:
                line=line.replace('\n',' ')
                requirement=line.strip()
                if requirement and requirement!='-e .':
                    requirement_lst.append(requirement)

    except FileNotFoundError:
        print("requirements.txt not found")

    return requirement_lst

setup(
    name="NetworkSecurity",
    version="0.0.1",
    author="Shreyan Ghosh",
    author_email="shreyan.loyality@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)