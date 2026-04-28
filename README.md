# 🥞 JSON Flattener

Data engineering utility that takes deeply nested, complex JSON payloads (common in NoSQL databases and external REST APIs) and deterministically flattens them into a single-level dictionary, ready for CSV export or SQL insertion.

## 🚀 Usage
```bash
python3 flatten.py data.json
```

## ⚙️ Example
Transforms:
```json
{"user": {"profile": {"name": "Piyush"}}}
```
Into:
```json
{"user_profile_name": "Piyush"}
```
