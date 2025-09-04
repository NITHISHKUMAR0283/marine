import os
from typing import Any, Dict, List, Optional

import duckdb
import h3


class LakehouseService:
    """Lakehouse facade for querying float metadata and time series.

    In dev, this uses DuckDB and local Parquet/Zarr paths. In prod, wire to Trino
    and S3 buckets with Delta/Iceberg tables.
    """

    def __init__(self) -> None:
        self.s3_endpoint = os.getenv("S3_ENDPOINT", "http://minio:9000")
        self.bucket = os.getenv("S3_BUCKET", "float-data")
        self.con = duckdb.connect(database=":memory:")
        self._init_meta_views()

    def _init_meta_views(self) -> None:
        self.con.execute(
            """
            CREATE TABLE IF NOT EXISTS floats_meta AS SELECT * FROM (
                VALUES
                  (1, 'argo-1', 37.7749, -122.4194),
                  (2, 'argo-2', 34.0522, -118.2437)
            ) AS t(id, name, lat, lon);
            """
        )

    def query_float_metadata(self, lat: Optional[float], lon: Optional[float], radius_km: float = 50) -> List[Dict[str, Any]]:
        if lat is None or lon is None:
            rows = self.con.execute("SELECT id, name, lat, lon FROM floats_meta").fetchall()
        else:
            origin_hex = h3.geo_to_h3(lat, lon, 5)
            rows = self.con.execute("SELECT id, name, lat, lon FROM floats_meta").fetchall()
            rows = [r for r in rows if h3.geo_to_h3(r[2], r[3], 5) == origin_hex]
        return [
            {"id": r[0], "name": r[1], "latitude": r[2], "longitude": r[3]}
            for r in rows
        ]


