from pathlib import Path

''' project root directory '''

BASE_DIR = Path(__file__).resolve().parent.parent

''' data directories '''

DATA_DIR = BASE_DIR / 'data'
RAW_DATA_DIR = DATA_DIR / 'raw'
PROCESSED_DATA_DIR = DATA_DIR / 'processed'

''' main files'''

TRAIN_FILE = RAW_DATA_DIR / 'train.csv'
TEST_FILE = RAW_DATA_DIR / 'test.csv'

SAMPLE_SUBMISSION_FILE = (
    RAW_DATA_DIR / 'sample_submission.csv'
)

''' supplementary datasets '''

TRAIN_EXTRA_DIR = RAW_DATA_DIR / 'train'
TEST_EXTRA_DIR = RAW_DATA_DIR / 'test'

SUPPLEMENTARY_FILES = [
    'VS.csv',
    'ECOG.csv',
    'ECG.csv',
    'QS1.csv',
    'QS2.csv',
    'PriorMED.csv',
    'PriorRAD.csv',
    'PriorSUR.csv'
]

''' experiment directories '''

ARTIFACTS_DIR = BASE_DIR / 'artifacts'
MODELS_DIR = ARTIFACTS_DIR / 'models'

SUBMISSIONS_DIR = BASE_DIR / 'submissions'


