"""A safe, in-memory demonstration of a successful export that changes IDs."""
import csv
import io
import json

SOURCE = "bin,item\n0072,buckle\nA-09,ribbon\n0000,thread\n"


def export(rows, as_text):
    result = []
    for row in rows:
        value = row["bin"]
        if not as_text and value.isdecimal():
            value = str(int(value))
        result.append({"bin": value, "item": row["item"]})
    return {"rows": len(result)}, json.dumps(result).encode("utf-8")


def main():
    rows = list(csv.DictReader(io.StringIO(SOURCE)))
    for as_text in (False, True):
        receipt, payload = export(rows, as_text)
        received = json.loads(payload.decode("utf-8"))
        same = rows == received
        codes = [item["bin"] for item in received]
        print(f"{'text' if as_text else 'auto'} | rows={receipt['rows']} | bins={codes} | exact={same}")
        if receipt != {"rows": 3} or same != as_text:
            raise SystemExit("Unexpected fixture result")
        if not as_text and codes != ["72", "A-09", "0"]:
            raise SystemExit("The expected loss did not occur")


if __name__ == "__main__":
    main()
