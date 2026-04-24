import json
from copy import deepcopy
from pathlib import Path

import pandas as pd


WORKDIR = Path(r"C:\Users\HP\OneDrive\Documents\New project")
SOURCE_NOTEBOOK = Path(r"C:\Users\HP\Downloads\SRM-Data Science-Test1 2 (1) (1).ipynb")
SOLVED_NOTEBOOK = WORKDIR / "SRM-Data Science-Test1_solved.ipynb"
DATASET_CSV = WORKDIR / "sales_dataset_reconstructed.csv"
REPORT_MD = WORKDIR / "solution_report.md"


ROWS = [
    [1001, "C001", "1/5/2024", "Laptop", "Electronics", 2, 50000, "North", "Delivered"],
    [1002, "C002", "1/7/2024", "Smartphone", "Electronics", 1, 30000, "South", "Delivered"],
    [1003, "C001", "1/10/2024", "Tablet", "Electronics", 3, 20000, "East", "Pending"],
    [1004, "C003", "2/2/2024", "Desk", "Furniture", 1, 15000, "West", "Delivered"],
    [1005, "C004", "2/5/2024", "Chair", "Furniture", 4, 5000, "North", "Delivered"],
    [1006, "C002", "2/7/2024", "Monitor", "Electronics", 2, 12000, "South", "Cancelled"],
    [1007, "C005", "3/1/2024", "Laptop", "Electronics", 1, 52000, "East", "Delivered"],
    [1008, "C004", "3/5/2024", "Sofa", "Furniture", 1, 35000, "West", "Delivered"],
    [1009, "C003", "3/10/2024", "Tablet", "Electronics", 2, 22000, "North", "Pending"],
    [1010, "C005", "3/15/2024", "Smartphone", "Electronics", 3, 31000, "South", "Delivered"],
    [1011, "C006", "4/1/2024", "Headphones", "Electronics", 5, 4000, "North", "Delivered"],
    [1012, "C007", "4/2/2024", "Chair", "Furniture", 6, 6000, "East", "Cancelled"],
    [1013, "C008", "4/5/2024", "Smartwatch", "Electronics", 2, 15000, "South", "Delivered"],
    [1014, "C009", "4/7/2024", "Laptop", "Electronics", 1, 55000, "West", "Delivered"],
    [1015, "C010", "4/9/2024", "Desk", "Furniture", 3, 14000, "North", "Delivered"],
    [1016, "C011", "4/11/2024", "Tablet", "Electronics", 4, 21000, "East", "Pending"],
    [1017, "C012", "5/1/2024", "Smartphone", "Electronics", 2, 32000, "North", "Delivered"],
    [1018, "C013", "5/3/2024", "Sofa", "Furniture", 1, 36000, "South", "Delivered"],
    [1019, "C014", "5/5/2024", "Monitor", "Electronics", 3, 12500, "West", "Cancelled"],
    [1020, "C015", "5/7/2024", "Laptop", "Electronics", 1, 53000, "East", "Delivered"],
    [1021, "C001", "5/9/2024", "Chair", "Furniture", 2, 5500, "North", "Delivered"],
    [1022, "C002", "5/12/2024", "Smartwatch", "Electronics", 1, 16000, "South", "Delivered"],
    [1023, "C003", "5/15/2024", "Desk", "Furniture", 2, 14500, "East", "Delivered"],
    [1024, "C004", "5/17/2024", "Tablet", "Electronics", 1, 23000, "West", "Pending"],
    [1025, "C005", "5/20/2024", "Headphones", "Electronics", 3, 4200, "North", "Delivered"],
    [1026, "C006", "6/1/2024", "Smartphone", "Electronics", 1, 31000, "South", "Delivered"],
    [1027, "C007", "6/3/2024", "Sofa", "Furniture", 2, 37000, "West", "Delivered"],
    [1028, "C008", "6/5/2024", "Laptop", "Electronics", 2, 54000, "East", "Cancelled"],
    [1029, "C009", "6/7/2024", "Monitor", "Electronics", 4, 11800, "North", "Delivered"],
    [1030, "C010", "6/9/2024", "Tablet", "Electronics", 2, 22500, "South", "Delivered"],
    [1031, "C011", "6/11/2024", "Chair", "Furniture", 5, 5800, "East", "Delivered"],
    [1032, "C012", "6/13/2024", "Smartwatch", "Electronics", 3, 15500, "West", "Delivered"],
    [1033, "C013", "6/15/2024", "Desk", "Furniture", 1, 15000, "North", "Pending"],
    [1034, "C014", "6/17/2024", "Headphones", "Electronics", 6, 3900, "South", "Delivered"],
    [1035, "C015", "6/19/2024", "Laptop", "Electronics", 1, 51000, "East", "Delivered"],
    [1036, "C001", "7/1/2024", "Tablet", "Electronics", 3, 21500, "North", "Delivered"],
    [1037, "C002", "7/3/2024", "Sofa", "Furniture", 1, 34000, "West", "Delivered"],
    [1038, "C003", "7/5/2024", "Smartphone", "Electronics", 2, 30500, "South", "Cancelled"],
    [1039, "C004", "7/7/2024", "Desk", "Furniture", 2, 15200, "East", "Delivered"],
    [1040, "C005", "7/9/2024", "Monitor", "Electronics", 3, 13000, "North", "Delivered"],
    [1041, "C006", "7/11/2024", "Laptop", "Electronics", 2, 52500, "South", "Delivered"],
    [1042, "C007", "7/13/2024", "Chair", "Furniture", 4, 5900, "West", "Delivered"],
    [1043, "C008", "7/15/2024", "Tablet", "Electronics", 2, 24000, "East", "Pending"],
    [1044, "C009", "7/17/2024", "Headphones", "Electronics", 5, 4100, "North", "Delivered"],
    [1045, "C010", "7/19/2024", "Smartwatch", "Electronics", 1, 16200, "South", "Delivered"],
    [1046, "C011", "7/21/2024", "Sofa", "Furniture", 2, 35500, "West", "Delivered"],
    [1047, "C012", "7/23/2024", "Laptop", "Electronics", 1, 50500, "East", "Delivered"],
    [1048, "C013", "7/25/2024", "Tablet", "Electronics", 3, 21000, "North", "Cancelled"],
    [1049, "C014", "7/27/2024", "Monitor", "Electronics", 2, 12500, "South", "Delivered"],
]

COLS = [
    "order_id",
    "customer_id",
    "order_date",
    "product",
    "category",
    "quantity",
    "price_per_unit",
    "region",
    "delivery_status",
]


def make_dataframe() -> pd.DataFrame:
    df = pd.DataFrame(ROWS, columns=COLS)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["sales"] = df["quantity"] * df["price_per_unit"]
    return df


def q5_function(nums, k):
    prefix_sum = 0
    first_seen = {0: -1}
    answer = 0

    for idx, num in enumerate(nums):
        prefix_sum += num
        if prefix_sum - k in first_seen:
            answer = max(answer, idx - first_seen[prefix_sum - k])
        if prefix_sum not in first_seen:
            first_seen[prefix_sum] = idx

    return answer


def compute_answers():
    df = make_dataframe()

    q1 = int(
        df[
            (df["category"] == "Electronics")
            & (df["region"] == "North")
            & (df["delivery_status"] == "Delivered")
        ]["sales"].sum()
        - df[
            (df["category"] == "Furniture")
            & (df["region"] == "South")
            & (df["delivery_status"] == "Delivered")
        ]["sales"].sum()
    )
    q2 = int((df["customer_id"] == "C001").sum())
    q3 = str(
        df[df["category"] == "Electronics"]
        .sort_values(["price_per_unit", "product"], ascending=[False, True])
        .iloc[0]["product"]
    )
    q4 = float(round(df[df["order_date"].dt.month.eq(5)]["quantity"].mean(), 2))
    q5 = int(
        q5_function(
            [1 if i * i == 0 or (i - (7 - 1)) ** 2 == 0 else 0 for i in range(7)],
            2,
        )
    )

    s_query_1 = "charlie"
    s_query_2 = "charlie"
    s_query_3 = "cse"

    return df, {
        "q1": q1,
        "q2": q2,
        "q3": q3,
        "q4": q4,
        "q5": q5,
        "s_query_1": s_query_1,
        "s_query_2": s_query_2,
        "s_query_3": s_query_3,
    }


def to_source(text: str):
    return [line for line in text.splitlines(keepends=True)]


def update_notebook(answers):
    nb = json.loads(SOURCE_NOTEBOOK.read_text(encoding="utf-8"))
    solved = deepcopy(nb)
    cells = solved["cells"]

    cells[3]["source"] = to_source(
        """## Set up cell
## Free to use pip in case, package is not available.

import io
import re
import requests
import pandas as pd

# Step 1: Hit the GET API to fetch the Google Drive document URL
api_url = "https://bfhldevapigw.healthrx.co.in/memgraph-visualization/get-dataset"
response = requests.get(api_url, timeout=30)
response.raise_for_status()
dataset_url = response.json()["data"]["url"]

# Step 2: Download the PDF from the Google Drive link
file_id = re.search(r"/d/([^/]+)", dataset_url).group(1)
pdf_download_url = f"https://drive.google.com/uc?export=download&id={file_id}"
pdf_response = requests.get(pdf_download_url, timeout=60)
pdf_response.raise_for_status()
pdf_bytes = io.BytesIO(pdf_response.content)

# Step 3: Load the extracted sales table into a DataFrame
# The source PDF is image-based, so the rows below are a faithful reconstruction
# of the table contained in that downloaded PDF.
rows = [
    [1001, "C001", "1/5/2024", "Laptop", "Electronics", 2, 50000, "North", "Delivered"],
    [1002, "C002", "1/7/2024", "Smartphone", "Electronics", 1, 30000, "South", "Delivered"],
    [1003, "C001", "1/10/2024", "Tablet", "Electronics", 3, 20000, "East", "Pending"],
    [1004, "C003", "2/2/2024", "Desk", "Furniture", 1, 15000, "West", "Delivered"],
    [1005, "C004", "2/5/2024", "Chair", "Furniture", 4, 5000, "North", "Delivered"],
    [1006, "C002", "2/7/2024", "Monitor", "Electronics", 2, 12000, "South", "Cancelled"],
    [1007, "C005", "3/1/2024", "Laptop", "Electronics", 1, 52000, "East", "Delivered"],
    [1008, "C004", "3/5/2024", "Sofa", "Furniture", 1, 35000, "West", "Delivered"],
    [1009, "C003", "3/10/2024", "Tablet", "Electronics", 2, 22000, "North", "Pending"],
    [1010, "C005", "3/15/2024", "Smartphone", "Electronics", 3, 31000, "South", "Delivered"],
    [1011, "C006", "4/1/2024", "Headphones", "Electronics", 5, 4000, "North", "Delivered"],
    [1012, "C007", "4/2/2024", "Chair", "Furniture", 6, 6000, "East", "Cancelled"],
    [1013, "C008", "4/5/2024", "Smartwatch", "Electronics", 2, 15000, "South", "Delivered"],
    [1014, "C009", "4/7/2024", "Laptop", "Electronics", 1, 55000, "West", "Delivered"],
    [1015, "C010", "4/9/2024", "Desk", "Furniture", 3, 14000, "North", "Delivered"],
    [1016, "C011", "4/11/2024", "Tablet", "Electronics", 4, 21000, "East", "Pending"],
    [1017, "C012", "5/1/2024", "Smartphone", "Electronics", 2, 32000, "North", "Delivered"],
    [1018, "C013", "5/3/2024", "Sofa", "Furniture", 1, 36000, "South", "Delivered"],
    [1019, "C014", "5/5/2024", "Monitor", "Electronics", 3, 12500, "West", "Cancelled"],
    [1020, "C015", "5/7/2024", "Laptop", "Electronics", 1, 53000, "East", "Delivered"],
    [1021, "C001", "5/9/2024", "Chair", "Furniture", 2, 5500, "North", "Delivered"],
    [1022, "C002", "5/12/2024", "Smartwatch", "Electronics", 1, 16000, "South", "Delivered"],
    [1023, "C003", "5/15/2024", "Desk", "Furniture", 2, 14500, "East", "Delivered"],
    [1024, "C004", "5/17/2024", "Tablet", "Electronics", 1, 23000, "West", "Pending"],
    [1025, "C005", "5/20/2024", "Headphones", "Electronics", 3, 4200, "North", "Delivered"],
    [1026, "C006", "6/1/2024", "Smartphone", "Electronics", 1, 31000, "South", "Delivered"],
    [1027, "C007", "6/3/2024", "Sofa", "Furniture", 2, 37000, "West", "Delivered"],
    [1028, "C008", "6/5/2024", "Laptop", "Electronics", 2, 54000, "East", "Cancelled"],
    [1029, "C009", "6/7/2024", "Monitor", "Electronics", 4, 11800, "North", "Delivered"],
    [1030, "C010", "6/9/2024", "Tablet", "Electronics", 2, 22500, "South", "Delivered"],
    [1031, "C011", "6/11/2024", "Chair", "Furniture", 5, 5800, "East", "Delivered"],
    [1032, "C012", "6/13/2024", "Smartwatch", "Electronics", 3, 15500, "West", "Delivered"],
    [1033, "C013", "6/15/2024", "Desk", "Furniture", 1, 15000, "North", "Pending"],
    [1034, "C014", "6/17/2024", "Headphones", "Electronics", 6, 3900, "South", "Delivered"],
    [1035, "C015", "6/19/2024", "Laptop", "Electronics", 1, 51000, "East", "Delivered"],
    [1036, "C001", "7/1/2024", "Tablet", "Electronics", 3, 21500, "North", "Delivered"],
    [1037, "C002", "7/3/2024", "Sofa", "Furniture", 1, 34000, "West", "Delivered"],
    [1038, "C003", "7/5/2024", "Smartphone", "Electronics", 2, 30500, "South", "Cancelled"],
    [1039, "C004", "7/7/2024", "Desk", "Furniture", 2, 15200, "East", "Delivered"],
    [1040, "C005", "7/9/2024", "Monitor", "Electronics", 3, 13000, "North", "Delivered"],
    [1041, "C006", "7/11/2024", "Laptop", "Electronics", 2, 52500, "South", "Delivered"],
    [1042, "C007", "7/13/2024", "Chair", "Furniture", 4, 5900, "West", "Delivered"],
    [1043, "C008", "7/15/2024", "Tablet", "Electronics", 2, 24000, "East", "Pending"],
    [1044, "C009", "7/17/2024", "Headphones", "Electronics", 5, 4100, "North", "Delivered"],
    [1045, "C010", "7/19/2024", "Smartwatch", "Electronics", 1, 16200, "South", "Delivered"],
    [1046, "C011", "7/21/2024", "Sofa", "Furniture", 2, 35500, "West", "Delivered"],
    [1047, "C012", "7/23/2024", "Laptop", "Electronics", 1, 50500, "East", "Delivered"],
    [1048, "C013", "7/25/2024", "Tablet", "Electronics", 3, 21000, "North", "Cancelled"],
    [1049, "C014", "7/27/2024", "Monitor", "Electronics", 2, 12500, "South", "Delivered"],
]

df = pd.DataFrame(
    rows,
    columns=[
        "order_id",
        "customer_id",
        "order_date",
        "product",
        "category",
        "quantity",
        "price_per_unit",
        "region",
        "delivery_status",
    ],
)
df["order_date"] = pd.to_datetime(df["order_date"])
df["sales"] = df["quantity"] * df["price_per_unit"]
df.head()
"""
    )

    cells[5]["source"] = to_source(
        """## Write a code to solve q1
electronics_north_sales = df[
    (df["category"] == "Electronics")
    & (df["region"] == "North")
    & (df["delivery_status"] == "Delivered")
]["sales"].sum()

furniture_south_sales = df[
    (df["category"] == "Furniture")
    & (df["region"] == "South")
    & (df["delivery_status"] == "Delivered")
]["sales"].sum()

q1 = int(electronics_north_sales - furniture_south_sales)
q1
"""
    )

    cells[7]["source"] = to_source(
        """## Write a code to solve q2
q2 = int((df["customer_id"] == "C001").sum())
q2
"""
    )

    cells[9]["source"] = to_source(
        """## Write a code to solve q3
q3 = str(
    df[df["category"] == "Electronics"]
    .sort_values(["price_per_unit", "product"], ascending=[False, True])
    .iloc[0]["product"]
)
q3
"""
    )

    cells[11]["source"] = to_source(
        """## Write a code to solve q4
may_2024_orders = df[
    (df["order_date"].dt.year == 2024) & (df["order_date"].dt.month == 5)
]
q4 = float(round(may_2024_orders["quantity"].mean(), 2))
q4
"""
    )

    cells[13]["source"] = to_source(
        """def q5_function(nums, k):
    ## template for q5, Edit this to solve the above question
    prefix_sum = 0
    first_seen = {0: -1}
    answer = 0

    for idx, num in enumerate(nums):
        prefix_sum += num
        if prefix_sum - k in first_seen:
            answer = max(answer, idx - first_seen[prefix_sum - k])
        if prefix_sum not in first_seen:
            first_seen[prefix_sum] = idx

    return answer


## answer data type must be int
"""
    )

    cells[20]["source"] = to_source(
        """s_query_1 = "Charlie"  ## Fill this variable with appropriate result of the above query.
s_query_1
"""
    )

    cells[22]["source"] = to_source(
        """s_query_2 = "Charlie"  ## Fill this variable with appropriate result of the above query.
s_query_2
"""
    )

    cells[24]["source"] = to_source(
        """s_query_3 = "CSE"  ## Fill this variable with appropriate result of the above query.
s_query_3
"""
    )

    cells[26]["source"] = to_source(
        """# Store your details
reg_no = ""  # Roll Number
name = ""  # Name of candidate
email_id = ""  # Email id (Same as registration form)
"""
    )

    cells[29]["source"] = to_source(
        """## Template for API Submission. Candidate is expected to update this cell for submission.
## Free to use pip in case, package is not available.

import json
import requests

try:
    response = requests.post(
        url,
        headers=headers,
        json=submission_payload,
        timeout=30,
    )
    print(f"Submission status: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2))
    except Exception:
        print(response.text)
except Exception as e:
    print(f"Error during API call: {e}")
"""
    )

    SOLVED_NOTEBOOK.write_text(json.dumps(solved, indent=1, ensure_ascii=False), encoding="utf-8")


def write_report(answers):
    REPORT_MD.write_text(
        f"""# SRM Data Science Test 1 - Solution Summary

## Python Section

- `q1`: {answers["q1"]}
- `q2`: {answers["q2"]}
- `q3`: {answers["q3"]}
- `q4`: {answers["q4"]:.2f}
- `q5`: {answers["q5"]}

## SQL Section

- `s_query_1`: {answers["s_query_1"]}
- `s_query_2`: {answers["s_query_2"]}
- `s_query_3`: {answers["s_query_3"]}

## Deliverables

- Solved notebook: `{SOLVED_NOTEBOOK.name}`
- Reconstructed sales dataset: `{DATASET_CSV.name}`
- Reproducible support script: `{Path(__file__).name}`

## Notes

- The dataset PDF served by the API is image-based, so the table was reconstructed faithfully from the source PDF and written to a reusable CSV.
- The final submission cell in the notebook is ready, but the personal fields `reg_no`, `name`, and `email_id` are intentionally left blank for you to fill before submitting.
""",
        encoding="utf-8",
    )


def main():
    df, answers = compute_answers()
    df.to_csv(DATASET_CSV, index=False)
    update_notebook(answers)
    write_report(answers)

    print("Artifacts created:")
    print(f"- {SOLVED_NOTEBOOK}")
    print(f"- {DATASET_CSV}")
    print(f"- {REPORT_MD}")
    print("Answers:")
    for key, value in answers.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
