import re
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

_REUTERS_PREFIX_RE = re.compile(
    r"^\s*[A-Z\s,.\-']{0,60}\(Reuters\)\s*-\s*", flags=re.IGNORECASE
)

MIN_WORDS = 20


def load_raw(data_dir: Path = DATA_DIR) -> pd.DataFrame:
    fake_path = data_dir / "Fake.csv"
    true_path = data_dir / "True.csv"

    if not fake_path.exists() or not true_path.exists():
        raise FileNotFoundError(
            f"No se encontraron Fake.csv / True.csv en {data_dir}. "
            "Ver data/README.md para instrucciones de descarga."
        )

    fake_df = pd.read_csv(fake_path)
    true_df = pd.read_csv(true_path)

    fake_df["label"] = 1
    true_df["label"] = 0

    df = pd.concat([fake_df, true_df], ignore_index=True)
    return df


def strip_reuters_prefix(text: str) -> str:
    if not isinstance(text, str):
        return ""
    return _REUTERS_PREFIX_RE.sub("", text, count=1)


def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""

    text = strip_reuters_prefix(text)
    text = text.lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def build_dataset(data_dir: Path = DATA_DIR) -> pd.DataFrame:
    df = load_raw(data_dir)

    df["title"] = df["title"].fillna("")
    df["text_clean"] = (df["title"] + " " + df["text"]).apply(clean_text)

    df["word_count"] = df["text_clean"].str.split().apply(len)
    df = df[df["word_count"] >= MIN_WORDS]

    before = len(df)
    df = df.drop_duplicates(subset="text_clean")
    after = len(df)
    print(f"Duplicados eliminados: {before - after}")

    df = df[["text_clean", "label"]].reset_index(drop=True)
    return df


def split_dataset(df: pd.DataFrame, seed: int = 42):
    train_df, temp_df = train_test_split(
        df, test_size=0.30, stratify=df["label"], random_state=seed
    )
    val_df, test_df = train_test_split(
        temp_df, test_size=0.50, stratify=temp_df["label"], random_state=seed
    )
    return train_df.reset_index(drop=True), val_df.reset_index(drop=True), test_df.reset_index(drop=True)


if __name__ == "__main__":
    dataset = build_dataset()

    print(f"Total de ejemplos despues de limpiar: {len(dataset)}")
    print(dataset["label"].value_counts(normalize=True).rename("proporcion"))

    train_df, val_df, test_df = split_dataset(dataset)
    print(f"Train: {len(train_df)} | Val: {len(val_df)} | Test: {len(test_df)}")

    print("\nEjemplo de texto limpio:")
    print(dataset["text_clean"].iloc[0][:200])