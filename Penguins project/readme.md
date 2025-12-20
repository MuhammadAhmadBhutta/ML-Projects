# Penguins ML Project

This project involves building a machine learning model to classify penguin islands. The dataset used is the popular Palmer Penguins dataset, which includes measurements such as bill length, bill depth, flipper length, body mass, species, islands, and sex of the penguins.

## Project Structure

```
/data
    ├── penguins.csv
/models
    ├── penguins_island_model.pkl
├── ml_notebook.ipynb
/readme.md

```
## libraries Used
- pandas
- numpy
- seaborn
- scikit-learn
- joblib
- matplotlib

## Load Dataset
we used seaborn library to load the palmer penguins dataset and save it as a csv file in the data folder.

## Imputing missing values
we fill missing values with simple imputer using mean strategy for numerical columns and most frequent strategy for categorical columns.

these columns have missing values:

| Column                | Values |
|-----------------------|----------|
| bill_length_mm       | 2 |
| bill_depth_mm        | 2 |
| flipper_length_mm    | 2 |
| body_mass_g          | 2 |
| sex                  | 11 |

## Encoding Categorical Variables
we used label encoding for the categorical columns 'species', 'island', and 'sex'.

### original and encoded values
| Original             | Encoded |
|-----------------------|----------|
| species = Adelie     | 0 |
| species = Chinstrap  | 1 |
| species = Gentoo     | 2 |
| sex = female         | 0 |
| sex = male           | 1 |
| island = Biscoe      | 0 |
| island = Dream       | 1 |
| island = Torgersen   | 2 |


## Split dataset 
'x' we use all columns except 'island' as features and 'y' for 'island' as target variable.

## split train and test dataset
we split the dataset into training and testing sets using an 80-20 split.

## Model Training
we used a RandomForestClassifier to train the model on the training data.
## Model Evaluation
we evaluated the model using accuracy score, confusion matrix, and classification report.
## Feature Importance
we analyzed feature importance to understand which features contributed most to the model's predictions.

## Check the confusion matrix and classification report with heatmap

![alt text](image.png)

## Model Prediction
we made a sample prediction using the trained model.

## Model Saving
we saved the trained model using joblib for future use.

---

## like and subscribe

### watch the more videos on data science & AI

[Code with Bhutta G](https://www.youtube.com/@CODEWITHBHUTTAG)

[AI & Data Science videos](https://youtube.com/playlist?list=PLYuotaueOE17B2JdVLWBn_GcAgBJcrY-i&si=hdDPkY0V4C1095FT)
