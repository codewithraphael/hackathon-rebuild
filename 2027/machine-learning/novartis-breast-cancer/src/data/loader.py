import sys
from pathlib import Path

import pandas as pd

if __package__:
    from ..configs.config import (
        SAMPLE_SUBMISSION_FILE,
        SUPPLEMENTARY_FILES,
        TEST_EXTRA_DIR,
        TEST_FILE,
        TRAIN_EXTRA_DIR,
        TRAIN_FILE,
    )
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from src.configs.config import (
        SAMPLE_SUBMISSION_FILE,
        SUPPLEMENTARY_FILES,
        TEST_EXTRA_DIR,
        TEST_FILE,
        TRAIN_EXTRA_DIR,
        TRAIN_FILE,
    )


class DataLoader:
    def __init__(self):
        self.train = None
        self.test = None
        self.sample_submission = None

        self.train_extra = {}
        self.test_extra = {}

    def load_main_data(self):
        print('loading main dataset')

        self.train = pd.read_csv(TRAIN_FILE)
        self.test = pd.read_csv(TEST_FILE)
        self.sample_submission = pd.read_csv(SAMPLE_SUBMISSION_FILE)

        print('main data loaded successfully')

        return (
            self.train,
            self.test,
            self.sample_submission,
        )

    def load_supplementary_data(self, split):
        if split == 'train':
            folder = TRAIN_EXTRA_DIR
        elif split == 'test':
            folder = TEST_EXTRA_DIR
        else:
            raise ValueError('split must be either train or test')

        datasets = {}

        print(f'loading {split} supplementary datasets')

        for filename in SUPPLEMENTARY_FILES:
            filepath = folder / filename

            if not filepath.exists():
                raise FileNotFoundError(f'dataset not found: {filepath}')

            name = Path(filename).stem
            datasets[name] = pd.read_csv(filepath)

            print(f'{name}: {datasets[name].shape}')

        if split == 'train':
            self.train_extra = datasets
        else:
            self.test_extra = datasets

        return datasets
