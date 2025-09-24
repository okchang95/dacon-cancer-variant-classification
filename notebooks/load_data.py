import pandas as pd

def load() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    train_path = "../data/train.csv"
    test_path = "../data/test.csv"
    sample_submission_path = "../data/sample_submission.csv"

    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)
    sample_df = pd.read_csv(sample_submission_path)

    print("train data shape:\t\t", train_df.shape)
    print("test data shape:\t\t", test_df.shape)
    print("submission sample shape:\t", sample_df.shape)
    return train_df, test_df, sample_df


# *: stop codon, X: unknown/ambiguous
AA_CODES = [
    "A","R","N","D","C","E","Q","G","H","I",
    "L","K","M","F","P","S","T","W","Y","V",
    "*","X"
]

SUBCLASSES = [
    'ACC',
    'BLCA',
    'BRCA',
    'CESC',
    'COAD',
    'DLBC',
    'GBMLGG',
    'HNSC',
    'KIPAN',
    'KIRC',
    'LAML',
    'LGG',
    'LIHC',
    'LUAD',
    'LUSC',
    'OV',
    'PAAD',
    'PCPG',
    'PRAD',
    'SARC',
    'SKCM',
    'STES',
    'TGCT',
    'THCA',
    'THYM',
    'UCEC',
    ]