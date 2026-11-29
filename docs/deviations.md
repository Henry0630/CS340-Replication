# Deviations from Paper Setup

| Item | Paper Setup | Our Setup | Reason |
|---|---|---|---|
| Go Version | Older version used in the paper | Go 1.22.4 | Unified reproduction environment, easily accessible |
| Reproduction Scale | Authors re-ran 41 bugs | Plan to reconstruct 15-20 bugs | Limited manpower and time; counting metrics are insensitive to scale |
| Hardware | Not specified in detail | Local host machine / Docker | Counting metrics are insensitive to hardware; will discuss in Limitations |
| Dataset Missing | 2 BoltDB blocking patches | 2 rows in our workbook (blocking rows 90 / 92) | The commit column stores issue IDs instead of hashes, so we cannot bind them to commits. |

- **Note**: Extracted model ≠ Complete application. All L2 results must explicitly state which layer they belong to.
