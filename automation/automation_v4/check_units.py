"""
check_units.py - Query the UnitList table from the OTM Access database.

Connects via Jet OLEDB 4.0 using a temp .ps1 file run through 32-bit PowerShell.
Prints Id, Name, Pos for each row ordered by Id.
"""

import subprocess
import tempfile
import os
import sys

DB_PATH = r"C:\Users\User\Documents\GitHub\MASHA\automation_v4\db_output\YAHAB_TestsDefinitions_atp_v0.6.data"
DB_PASSWORD = r"Y8&j3*Eq7!OsN#"
POWERSHELL_32 = r"C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"


def run_ps(script_text):
    with tempfile.NamedTemporaryFile(mode='w', suffix='.ps1', delete=False, encoding='utf-8') as f:
        f.write(script_text)
        tmp_path = f.name
    try:
        result = subprocess.run(
            [POWERSHELL_32, "-ExecutionPolicy", "Bypass", "-File", tmp_path],
            capture_output=True,
            text=True,
            timeout=30
        )
    finally:
        os.unlink(tmp_path)
    return result


def build_list_tables_script(db_path, db_pass):
    # Use string concatenation to avoid .format() conflicts with PS $ variables
    return (
        "$ErrorActionPreference = 'Stop'\n"
        "$connStr = \"Provider=Microsoft.Jet.OLEDB.4.0;Data Source=" + db_path + ";Jet OLEDB:Database Password=" + db_pass + ";\"\n"
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)\n"
        "$conn.Open()\n"
        "$schema = $conn.GetOleDbSchemaTable(\n"
        "    [System.Data.OleDb.OleDbSchemaGuid]::Tables,\n"
        "    @($null, $null, $null, 'TABLE')\n"
        ")\n"
        "foreach ($row in $schema.Rows) {\n"
        "    Write-Output $row[\"TABLE_NAME\"]\n"
        "}\n"
        "$conn.Close()\n"
    )


def build_query_script(db_path, db_pass, table_name):
    # Primary key column is UnitListId (not Id)
    return (
        "$ErrorActionPreference = 'Stop'\n"
        "$connStr = \"Provider=Microsoft.Jet.OLEDB.4.0;Data Source=" + db_path + ";Jet OLEDB:Database Password=" + db_pass + ";\"\n"
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)\n"
        "$conn.Open()\n"
        "$cmd = $conn.CreateCommand()\n"
        "$cmd.CommandText = \"SELECT UnitListId, Name, Pos FROM [" + table_name + "] ORDER BY UnitListId\"\n"
        "$reader = $cmd.ExecuteReader()\n"
        "Write-Output \"Id|Name|Pos\"\n"
        "while ($reader.Read()) {\n"
        "    $id   = $reader[\"UnitListId\"]\n"
        "    $name = $reader[\"Name\"]\n"
        "    $pos  = $reader[\"Pos\"]\n"
        "    Write-Output \"$id|$name|$pos\"\n"
        "}\n"
        "$reader.Close()\n"
        "$conn.Close()\n"
    )


def find_unit_table(table_names):
    """Return the best-matching units table name (case-insensitive)."""
    lower_map = {n.lower(): n for n in table_names}
    for candidate in ["unitlist", "units", "unit", "unitslist"]:
        if candidate in lower_map:
            return lower_map[candidate]
    return None


def main():
    # Step 1: list all user tables in the DB
    script = build_list_tables_script(DB_PATH, DB_PASSWORD)
    result = run_ps(script)
    if result.returncode != 0:
        print("ERROR listing tables:")
        print(result.stderr.strip())
        sys.exit(1)

    all_tables = [line.strip() for line in result.stdout.strip().splitlines() if line.strip()]
    print("Tables in DB:")
    for t in sorted(all_tables):
        print(" ", t)
    print()

    # Step 2: locate the units table
    table_name = find_unit_table(all_tables)
    if table_name is None:
        print("Could not find a units table among the tables listed above.")
        sys.exit(1)

    print(f"Using table: {table_name}\n")

    # Step 3: query Id, Name, Pos ordered by Id
    script = build_query_script(DB_PATH, DB_PASSWORD, table_name)
    result = run_ps(script)
    if result.returncode != 0:
        print("ERROR querying table:")
        print(result.stderr.strip())
        sys.exit(1)

    lines = result.stdout.strip().splitlines()
    if not lines:
        print("No output returned from database.")
        sys.exit(1)

    # lines[0] is the header "Id|Name|Pos"
    data_rows = lines[1:]

    print(f"{'Id':<6} {'Name':<20} {'Pos'}")
    print("-" * 40)
    for line in data_rows:
        parts = line.split("|", 2)
        if len(parts) == 3:
            id_val, name_val, pos_val = parts
            print(f"{id_val:<6} {name_val:<20} {pos_val}")
        else:
            print("Unparseable row:", line)

    print(f"\nTotal rows: {len(data_rows)}")


if __name__ == "__main__":
    main()
