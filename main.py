import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

from model import Prediction


def make_prediction(inputs: list[float], outputs: list[float], input_value: float, plot: bool = False) -> Prediction:
    if len(inputs) != len(outputs):
        raise Exception('Length of "inputs" and "outputs" must match.')

    # Create a datafrane for our data
    df = pd.DataFrame({'inputs': inputs, 'outputs': outputs})

    # reshape the data using Numpy (X: Inputs, y: outputs)
    X = np.array(df['inputs']).reshape(-1,1)
    y = np.array(df['outputs']).reshape(-1,1)

    # split data into training data to test our model
    train_X, test_X, train_y, test_y = train_test_split(X, y, random_state=0, test_size=0.2)

    # initialize model and test it
    model = LinearRegression()
    model.fit(train_X, train_y)

    # predicion
    y_prediction = model.predict([[input_value]])
    y_line = model.predict(X)

    # testing for accuracy
    y_test_prediction = model.predict(test_X)

    # plot
    if plot:
        display_plot(inputs=X, outputs=y, y_line=y_line)

    return Prediction(value=y_prediction[0][0],
                      r2_score=r2_score(test_y, y_test_prediction),
                      slope=model.coef_[0][0],
                      intercept=model.intercept_[0],
                      mean_absolute_error=mean_absolute_error(test_y, y_test_prediction))


def display_plot(inputs: list[float], outputs: list[float], y_line):
    plt.scatter(inputs, outputs, s=12)
    plt.xlabel('Inputs')
    plt.ylabel('Outputs')
    plt.plot(inputs, y_line, color='r')
    plt.show()

if __name__ == '__main__':
    years: list[int] = [1,2,3,4,5,6,7,8,9,10]
    earnings: list[int] = [1000,800,2000,1500,3400,3700,4000,3800,5000,4800]

    my_input: int = 29

    prediction: Prediction = make_prediction(inputs=years, outputs=earnings, input_value=my_input, plot=True)
    print(f'Input: {my_input}')
    print(prediction)

    print(f'Year 30: {prediction.slope * 30}')
    print(f'Year 40: {prediction.slope * 40}')
    print(f'Year 50: {prediction.slope * 50}')