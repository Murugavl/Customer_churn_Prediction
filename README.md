# Customer Churn Prediction

This app estimates whether a phone customer may leave their service, based on their account and calling details. Enter the details in the web page to see a churn estimate and probability.

The app runs locally on your computer. You can start it with Python or run it in Docker.

## What you need

- **For local use:** Python 3.11
- **For Docker:** Docker Desktop running on your computer

## Run it with Python on Windows

Open PowerShell in the project folder and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell says the model file `churn_model.joblib` is missing, create it from the included sample data:

```powershell
python train_model.py
```

Start the app:

```powershell
python -m waitress --listen=127.0.0.1:5000 app:app
```

Open **http://localhost:5000** in your browser. Leave the PowerShell window open while you use the app. Press **Ctrl+C** in that window to stop it.

## Use the app

1. Enter the customer's account and calling details.
2. Choose whether the customer has an international plan or voicemail plan.
3. Select **Predict churn**.
4. Read the result and estimated churn probability.

The estimate is a prediction, not a guarantee of what a customer will do.

## Run it in Docker

Docker Desktop must be running. These commands assume the `customer-churn-prediction` image is already available on your computer:

```powershell
docker image ls
docker run --rm --name customer-churn-app -p 5000:5000 customer-churn-prediction
```

Keep the terminal open, then visit **http://localhost:5000** in your browser. Press **Ctrl+C** to stop the container.

If port 5000 is already in use, map a different port on your computer, for example:

```powershell
docker run --rm --name customer-churn-app -p 5001:5000 customer-churn-prediction
```

Then open **http://localhost:5001**.

## Troubleshooting

- **The page does not open:** Make sure the app or container is still running, then use `http://localhost:5000` (or the alternate port you selected). Do not use `0.0.0.0` as the browser address.
- **The model file is missing:** Activate the virtual environment, install the requirements, then run `python train_model.py`.
- **Docker says the image cannot be found:** The image must already exist locally before you can run the Docker command.
- **Some page styling is missing:** The Tailwind styles are loaded from the internet, so check your internet connection and refresh the page.
