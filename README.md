# Mapping

# Mapping: Accidents by Austrian Bundesland

Interactive choropleth map of [describe the data, e.g. deadly accidents] in the nine Austrian Bundesländer, 2016-2025, built with a marimo notebook. Values are shown as raw counts and per 1,000 inhabitants.

## Project structure

```
.
├── my_notebook.py        # marimo notebook (analysis and map)
├── requirements.txt      # Python dependencies
├── data/
│   ├── deadlyaccidents.csv       # accidents per Bundesland and year
│   ├── population.csv            # population per Bundesland and year
│   └── laender_999_geo.json      # state boundaries (GeoJSON)
└── README.md
```

## Data sources

- **Accidents:** [source, publisher, download date]
- **Population:** Statistik Austria, "Bevölkerung zu Jahresbeginn nach Bundesland" [link, download date]
- **Boundaries:** [GeoJSON-TopoJSON-Austria](https://github.com/ginseng666/GeoJSON-TopoJSON-Austria) (simplified, 2021)

Please check the licence terms of each source before reusing the data.

## Setup

Requires Python [3.12 or the version you used] and Git.

```
git clone https://github.com/Palfi1027/Mapping.git
cd Mapping
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```
marimo edit my_notebook.py      # editable notebook in the browser
marimo run my_notebook.py       # read-only app view
```

In VS Code, open the project folder itself (not a parent folder), install the Python and marimo extensions, and select the interpreter from `.venv`.

To export the interactive map as a standalone page:

```
marimo export html my_notebook.py -o accident_map.html
```

## Notes

- The CSV files use `;` as separator and UTF-8 encoding.
- The map is normalised by population: rate = count / population × 1,000.

## Author

Albert Pálfi

## AI usage

Generative AI (Claude, by Anthropic) was used as a coding assistant during this project. It helped with:

- building the plotly choropleth and joining the data to the state boundaries
- setting up the environment, the Git/GitHub workflow and this README

I reviewed, ran and adapted the generated code, and I checked the results against the source data. 