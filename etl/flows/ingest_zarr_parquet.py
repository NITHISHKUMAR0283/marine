from pathlib import Path
from typing import Optional

import pandas as pd
import zarr
from prefect import flow, task


@task
def read_example_csv(path: str) -> pd.DataFrame:
    df = pd.DataFrame({"id": [1, 2], "name": ["argo-1", "argo-2"], "lat": [37.77, 34.05], "lon": [-122.41, -118.24]})
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out)
    return df


@task
def write_zarr(df: pd.DataFrame, out_path: str) -> str:
    store = zarr.DirectoryStore(out_path)
    root = zarr.group(store=store, overwrite=True)
    root.create_dataset("lat", data=df["lat"].values)
    root.create_dataset("lon", data=df["lon"].values)
    return out_path


@flow
def ingest_example(parquet_path: str = "/data/floats.parquet", zarr_path: str = "/data/floats.zarr") -> None:
    df = read_example_csv(parquet_path)
    write_zarr(df, zarr_path)


if __name__ == "__main__":
    ingest_example()


