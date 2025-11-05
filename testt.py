from typing import Any, Dict, List

import polars as pl

df = pl.read_csv("sales_data.csv")
def polars_dtype_to_str(dtype: pl.datatypes.DataType) -> str:
    # Normalize Polars dtype to a stable string
    return str(dtype)


def infer_schema(df: pl.DataFrame) -> List[Dict[str, Any]]:
    schema: List[Dict[str, Any]] = []
    null_counts = df.null_count().to_dict(as_series=False)
    for col, dtype in df.schema.items():
        nullable = bool(null_counts.get(col, [0])[0] > 0)
        schema.append({
            "name": col,
            "type": polars_dtype_to_str(dtype),
            "nullable": nullable,
        })
    # sort for stable ordering
    schema.sort(key=lambda c: c["name"])
    return schema


sch = infer_schema(df)
print(sch)
