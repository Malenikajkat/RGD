from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as readme_file:
    long_description = readme_file.read()

requirements = [
    "PySide6>=6.9.2",
    "SQLAlchemy>=2.0.0",
    "psutil>=5.9.0",
    "wheel>=0.38.4",
]

setup(
    name='ticket_booking_system',
    version='1.0.0',
    description='Система бронирования билетов.',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='Malenikajkat',
    author_email='malenikajkat@mail.ru',
    license='MIT License',
    packages=find_packages(where='src'),
    package_dir={'':'src'},
    include_package_data=True,
    install_requires=requirements,
    python_requires='>=3.8',
    entry_points={
        'console_scripts': ['ticket_booking_system=src.main:main'],
    },
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Operating System :: Microsoft :: Windows',
        'Topic :: Software Development :: Libraries :: Application Frameworks',
    ],
)