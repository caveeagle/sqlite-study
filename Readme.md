# SQLite Practice Examples

## Description
This repository contains simple practice examples for working with **SQLite**.  
There is particularly <font color="red">nothing interesting</font> here — for real AI/ML tasks this format is generally inconvenient and not very useful.

## Files
- `*.sqlite` — test SQLite database files  
- `*.py` — Python scripts demonstrating basic operations

## Interesting Notes
### `row_factory`
Using `row_factory` allows you to access query results by column name rather than by index.  
**IMPORTANT:** you must set `row_factory` **before** calling `cursor()`.

### SQLite Column Type Limitation
SQLite does **not** allow changing a column type after a table has been created.  
For example, you cannot later redefine a column as `NOT NULL`.

