# Newsdesk

Newsdesk classifies English news as Business, Entertainment, Health, or Science & Technology.
Paste a headline or article into the browser app to see the predicted category and scores for all four topics.
This is Project 3 of the NLP capstone.

![Newsdesk predicting Science and Technology from a sample headline](docs/screenshots/classifier-desktop.png)

## Run the app

Use Python 3.12.
The trained model is included, so the app runs without downloading the dataset or calling an external prediction service.

~~~bash
python -m pip install -r requirements.txt
python app.py
~~~

Open [Newsdesk on localhost](http://127.0.0.1:8000).
Select a sample or paste your own text, then click **Classify News**.
Use `python app.py --port 8001` if port 8000 is busy.

## Reproduce the experiment

~~~bash
python -m pip install -r requirements-training.txt
python -m newsdesk.train
python -m unittest discover -s tests -v
~~~

The training command downloads the UCI archive to `.local/` on its first run.
Use `--dataset` with a path on a data drive or to an existing UCI ZIP or `newsCorpora.csv` TSV.
Use `--output` to keep a reproduction run separate from the bundled artifacts.
On Windows, for example, run `python -m newsdesk.train --dataset D:\newsdesk-capstone\news-aggregator.zip` if the archive is stored there.

The [training notebook](notebooks/news-topic-classification.ipynb) walks through cleaning, exploratory analysis, the story-disjoint split, model comparison, and evaluation.
It can be run with the training dependencies and a Python Jupyter kernel.
Set `NEWSDESK_DATASET` and `NEWSDESK_OUTPUT` before launching Jupyter to use a dataset and output directory on another drive.
The optional [browser check](tests/browser_check.py) uses Playwright against a running app and captures desktop and mobile screenshots.

## Model results

The selected TF-IDF and logistic regression pipeline achieved **90.57% accuracy** and **0.8948 macro F1** on 61,134 held-out headlines from 1,081 distinct stories.
The validation macro F1 was 0.8922 for logistic regression, 0.8855 for multinomial Naive Bayes, and 0.1362 for the majority-class baseline.

The model learned from headlines, so the test results apply to headlines.
Full articles can be entered, but their accuracy was not measured.
The app displays model scores, which are uncalibrated probabilities.
Unsupported topics can be assigned to the closest available class.

## Capstone materials

- [Project plan](plan.md)
- [Report and demo notes](docs/project-report.md)
- [Project 3 PowerPoint](docs/project-3-newsdesk.pptx)
- [Exploratory analysis](artifacts/eda.png)
- [Confusion matrix](artifacts/confusion-matrix.png)
- [Machine-readable evaluation](artifacts/metrics.json)
- [Desktop and mobile screenshots](docs/screenshots/)

## Dataset credit

Gasparetti, F. (2017). News Aggregator. UCI Machine Learning Repository. [Dataset and DOI](https://doi.org/10.24432/C5F61C).
The corpus is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
This project normalizes and deduplicates the 2014 headlines, uses their story IDs to partition the data, and trains and evaluates a classifier.
