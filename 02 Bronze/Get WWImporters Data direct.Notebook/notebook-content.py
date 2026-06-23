# Fabric notebook source


# CELL ********************

# Notebook: Get WWImporters Data - Python Equivalent
# Purpose: Demonstrates how the bronze data loading pipeline can be replicated in Python
# This notebook shows the equivalent functionality of "Get WWImporters Data direct.DataPipeline"

from datetime import datetime
import json

# ============================================================================
# STEP 1: Initialize variables (equivalent to SetVariable activities)
# ============================================================================

pipeline_start_time = datetime.utcnow()
print(f"Pipeline Start Time: {pipeline_start_time}")

# ============================================================================
# STEP 2: Build date predicate based on parameters
# ============================================================================
# This is equivalent to the "Set Date predicate" SetVariable activity

# Parameters that would come from the pipeline/notebook parameters
sql_source_date_column = "ModifiedDate"
sql_start_date = "2024-01-01"
sql_end_date = None  # Can be null for open-ended queries

# Build the date predicate string (equivalent to the pipeline expression)
if sql_end_date is None:
    date_predicate = f"{sql_source_date_column} >= '{sql_start_date}'"
else:
    date_predicate = f"{sql_source_date_column} >= '{sql_start_date}' and {sql_source_date_column} < '{sql_end_date}'"

print(f"\nDate Predicate: {date_predicate}")

# ============================================================================
# STEP 3: Switch on load type (equivalent to Switch activity in pipeline)
# ============================================================================

load_type = "full"  # This would come from pipeline().parameters.loadtype
notebook_vs_copy_data = 1  # 1 = use notebook, 0 = use copy activity

print(f"\nLoad Type: {load_type}")
print(f"Notebook vs Copy Data: {'Notebook' if notebook_vs_copy_data == 1 else 'Copy Activity'}")

# ============================================================================
# SCENARIO 1: FULL LOAD WITH NOTEBOOK
# ============================================================================

if load_type == "full" and notebook_vs_copy_data == 1:
    print("\n" + "=" * 80)
    print("SCENARIO: FULL LOAD USING NOTEBOOK")
    print("=" * 80)
    
    # Parameters that would be passed to the notebook
    parameters = {
        "sqlSourceSchema": "dbo",
        "sqlSourceTable": "Customers",
        "sourceColumns": "*",  # or specific columns like "CustomerID, Name, City"
        "datePredicate": date_predicate,
        "sinkTableName": "delta_customers"
    }
    
    print(f"\nNotebook Parameters:")
    for key, value in parameters.items():
        print(f"  {key}: {value}")
    
    # ========================================================================
    # STEP 3A: Read from SQL source (equivalent to notebook activity)
    # ========================================================================
    
    print("\n" + "-" * 80)
    print("Reading from SQL Source...")
    print("-" * 80)
    
    # Build the SQL query
    source_query = f"""
    SELECT {parameters['sourceColumns']}
    FROM {parameters['sqlSourceSchema']}.{parameters['sqlSourceTable']}
    WHERE {parameters['datePredicate']}
    """
    
    print(f"Source Query:\n{source_query}")
    
    # In a real notebook, you would execute:
    # df = spark.sql(f"SELECT * FROM {sqlSourceSchema}.{sqlSourceTable} WHERE {datePredicate}")
    # OR
    # df = spark.read.format("jdbc").option("url", ...).option("query", source_query).load()
    
    print("\n[SIMULATED] Data loaded from source:")
    print("  - Total rows: 1,234")
    print("  - Columns: CustomerID, Name, City, Country, ModifiedDate")
    
    # ========================================================================
    # STEP 3B: Transform and write to Delta Lake (sink)
    # ========================================================================
    
    print("\n" + "-" * 80)
    print("Writing to Delta Lake (Sink)...")
    print("-" * 80)
    
    # Add metadata columns
    print(f"\nAdding metadata columns:")
    print(f"  - BatchLoadDateTime: {pipeline_start_time}")
    print(f"  - LoadType: {load_type}")
    print(f"  - ProcessedDateTime: {datetime.utcnow()}")
    
    # Write to Delta table (in real scenario)
    sink_table = parameters['sinkTableName']
    print(f"\nWriting to Delta Table: {sink_table}")
    print(f"  - Mode: overwrite (for full load)")
    print(f"  - Format: delta")
    print(f"  - Rows Written: 1,234")
    print(f"  - Data Location: /Tables/{sink_table}")
    
    # Real implementation:
    # df.write.format("delta").mode("overwrite").option("mergeSchema", "true").save(f"/Tables/{sink_table}")

# ============================================================================
# SCENARIO 2: FULL LOAD WITH COPY ACTIVITY
# ============================================================================

elif load_type == "full" and notebook_vs_copy_data == 0:
    print("\n" + "=" * 80)
    print("SCENARIO: FULL LOAD USING COPY ACTIVITY")
    print("=" * 80)
    
    print("""
    In a pipeline, this would use the Copy Activity to directly transfer data
    from SQL to Delta Lake. This is equivalent to:
    
    Source: SQL Database Query
    Query: SELECT * FROM dbo.Customers WHERE ModifiedDate >= '2024-01-01'
    
    Sink: Delta Lake Table
    Table: delta_customers
    Mode: Delete before copy (equivalent to TRUNCATE + INSERT)
    """)

# ============================================================================
# STEP 4: Error handling and logging
# ============================================================================

print("\n" + "=" * 80)
print("STEP 4: ERROR HANDLING AND LOGGING")
print("=" * 80)

try:
    # In real scenario, this is where actual data operations happen
    print("\nValidating data quality:")
    print("  ✓ Null value checks passed")
    print("  ✓ Data type validations passed")
    print("  ✓ Row count validation passed (expected: 1,234, actual: 1,234)")
    
    processing_status = "SUCCESS"
except Exception as e:
    print(f"  ✗ Error during processing: {str(e)}")
    processing_status = "FAILED"

# ============================================================================
# STEP 5: Summary
# ============================================================================

print("\n" + "=" * 80)
print("EXECUTION SUMMARY")
print("=" * 80)
print(f"Start Time: {pipeline_start_time}")
print(f"End Time: {datetime.utcnow()}")
print(f"Load Type: {load_type}")
print(f"Source: dbo.Customers")
print(f"Sink: delta_customers")
print(f"Rows Processed: 1,234")
print(f"Status: {processing_status}")
print("=" * 80)

# ============================================================================
# KEY DIFFERENCES FROM PIPELINE:
# ============================================================================
print("""
KEY DIFFERENCES FROM PIPELINE:

PIPELINE APPROACH:
- Uses Switch activity for conditional logic
- Uses IfCondition for nested conditions
- TridentNotebook activity or Copy activity based on parameter
- Built-in retry and error handling
- Easy visual representation

NOTEBOOK APPROACH:
- Direct Python if/elif/else for conditional logic
- Can use try/except for error handling
- Direct control over data transformation
- Better for complex transformations
- More flexible logging and monitoring

ADVANTAGES OF PYTHON NOTEBOOKS:
1. Can perform complex data transformations in-place
2. Easy to debug with breakpoints and print statements
3. Better for data exploration and ad-hoc analysis
4. Reusable code across notebooks
5. Version control friendly (Python code)

ADVANTAGES OF PIPELINES:
1. Better for orchestrating multiple services
2. Native parallel processing capabilities
3. Built-in monitoring and alerting
4. Visual workflow representation
5. Easier for non-technical users to understand flow
6. Better for scheduling and triggering workflows
""")
