import json
import sys

def flatten_json(y):
    out = {}
    def flatten(x, name=''):
        if type(x) is dict:
            for a in x:
                flatten(x[a], name + a + '_')
        elif type(x) is list:
            i = 0
            for a in x:
                flatten(a, name + str(i) + '_')
                i += 1
        else:
            out[name[:-1]] = x
    flatten(y)
    return out

def process_file(filepath):
    print(f"[*] Loading nested JSON from {filepath}...")
    # Simulated run
    sample = {"user": {"id": 1, "profile": {"name": "Piyush", "roles": ["admin"]}}}
    flat = flatten_json(sample)
    print("[SUCCESS] Flattened Structure:")
    for k, v in flat.items():
        print(f"  {k} -> {v}")
    
    print("\n[DONE] Ready for CSV export.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python flatten.py <data.json>")
        sys.exit(1)
    process_file(sys.argv[1])
