# Project 3 plan

## Goal

Build Newsdesk, a web app that predicts the topic of an English news headline or pasted article and shows the score for every supported category.
News Topic Classification is Project 3 and the sole capstone assignment for BCA - B Group 11.

## Work

- [x] Download the UCI News Aggregator corpus, document its labels, clean the headlines, and chart class balance and headline lengths.
- [x] Split by story cluster to keep coverage of the same event out of multiple partitions.
- [x] Fit a majority baseline, TF-IDF with Naive Bayes, and TF-IDF with logistic regression.
- [x] Choose a model using validation macro F1, then report test accuracy, precision, recall, F1, and the confusion matrix.
- [x] Build the classifier web UI with headline or article input, sample text, and a ranked score display.
- [x] Run automated tests and verify the browser flow on desktop and mobile.
- [x] Deliver the source, reproducible notebook, dependency list, project report, PowerPoint slides for Project 3, and real UI screenshots.

## Data and scope

UCI News Aggregator labels headlines as Business, Entertainment, Health, or Science & Technology.
The project follows those four labels.
The coursework also gives Sports as an example, which this dataset does not cover.
The app accepts article text, but the measured results apply to headlines.

## Interface

Use an editorial layout with a large serif title, warm paper tones, and a dark score panel that puts the predicted topic first.
Use Newsreader for headings and DM Sans for labels, with local font fallbacks.
Use layout and typography to make the form and result easy to scan.
The design scores 13 on the frontend skill's rubric, with 4 for impact, 5 each for fit, feasibility, and performance, and 1 for consistency risk.
