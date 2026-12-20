import pandas as pd

if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@data_loader
def load_data(*args, **kwargs):
    file_path = "E:/Desktop/de_uber_project/uber_data.csv"
    df = pd.read_csv(file_path)
    return df


@test
def test_output(output, *args) -> None:
    assert output is not None, 'The output is undefined'