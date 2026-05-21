# Movie Dataset Flask App

A simple Flask web application that reads movie data from a CSV file and displays movie information using HTML templates.

---

## Features

- View complete movie dataset
- Search movies using:
  - Movie ID
  - Movie Name
- Error handling for invalid searches
- CSV file handling using Python
- Dynamic HTML pages using Jinja2 templates

---

## Technologies Used

- Python
- Flask
- HTML
- Jinja2
- CSV Module
- Matplotlib

---

## Project Structure

```bash
project-folder/
│
├── app.py
├── movie_dataset_50_rows.csv
│
├── templates/
│   ├── index.html
│   ├── movies.html
│   ├── movie.html
│   └── error.html
│
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <your-github-repository-link>
```

### Move into Project Folder

```bash
cd project-folder
```

### Create Virtual Environment

```bash
python -m venv env
```

### Activate Virtual Environment

#### Windows

```bash
env\Scripts\activate
```

#### Mac/Linux

```bash
source env/bin/activate
```

---

## Install Requirements

```bash
pip install flask matplotlib
```

---

## Run Application

```bash
python app.py
```

---

## Open in Browser

```bash
http://127.0.0.1:5000
```

---

## Search Functionality

Users can:

- Search movie by Movie ID
- Search movie by Movie Name
- View all movies

If movie data is not found, an error page is displayed.

---

## Templates Used

| Template | Purpose |
|---|---|
| index.html | Homepage |
| movies.html | Shows all movies |
| movie.html | Shows single movie details |
| error.html | Displays error message |

---

## Example Features

### Homepage

- Radio button selection
- Input field
- Submit form

### Movie Details Page

Displays:

- Movie ID
- Title
- Release Year
- Genre
- Director
- Studio
- IMDb Rating
- Rotten Tomatoes Rating

---

## Future Improvements

- Add POST request support
- Add database integration
- Add charts using Matplotlib
- Add Bootstrap styling
- Add case-insensitive search
- Add genre filtering

---

## Author

Aquib Akhtar

---

## License

This project is created for learning Flask and Jinja2.