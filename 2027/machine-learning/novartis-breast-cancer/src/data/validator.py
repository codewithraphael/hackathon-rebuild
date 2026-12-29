import pandas as pd 


class DataValidator:

    @staticmethod
    def validate_dataframe(df, name):

        print(f'validating: {name}')

        if not isinstance(df, pd.DataFrame):
            raise TypeError(
                f'{name} is not a pandas dataframe'
            )
        
        if df.empty:
            raise ValueError(
                f'{name} is empty'
            )
        
        if df.columns.duplicated().any():
            raise ValueError(
                f'{name} contains duplicate columns'
            )

        print('rows:', df.shape[0])
        print('columns:', df.shape[1])
        print('missing values:', df.isnull().sum().sum())
        print('duplicated rows:', df.duplicated().sum()) 