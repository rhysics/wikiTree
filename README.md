# wikiTree

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/release/python-390/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](https://opensource.org/licenses/MIT)

A framework to convert Wikipedia article edit histories into [ROOT](https://root.cern/) [1] trees for analysis.

## File Reduction 
wikiTree is designed to efficiently process and reduce large Wikipedia XML dump files into a more manageable ROOT tree format, enabling easier data analysis and manipulation.

|article|Number of Revisions| XML Dump Size (bytes)| ROOT Tree Size (bytes)| Reduction |
|-------|--------------|---------------------------|-----------------------|-----------|
|Trains | 1000         | 15301346                  | 1153432               | |
|Particle Physics | 1000 | 16942429 |  1287648               | |

## Features

- Converts Wikipedia [XML dumps](https://en.wikipedia.org/wiki/Special:Export) [2] into ROOT trees

## Quick Start

To use wikiTree, follow these steps:

## Links

[1] https://root.cern/

[2] https://en.wikipedia.org/wiki/Special:Export