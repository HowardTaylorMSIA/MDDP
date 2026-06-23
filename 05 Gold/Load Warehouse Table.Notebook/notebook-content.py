# Fabric notebook source


# CELL ********************

# Notebook: Load Warehouse Table - Python Equivalent
# Purpose: Demonstrates how the warehouse loading pipeline can be replicated in Python
# This notebook shows the equivalent functionality of "Load Warehouse Table.DataPipeline"

from datetime import datetime
import json

# ============================================================================
# STEP 1: Initialize variables (equivalent to SetVariable activity)
# ============================================================================

pipeline_start_time = datetime.utcnow()
print(f"Pipeline Start Time: {pipeline_start_time}")

# ============================================================================
# STEP 2: Define pipeline parameters
# ============================================================================

# These would come from pipeline parameters
parameters = {
    "loadType": "full",  # or "incremental"
    "sourceSchema": "silver",
    "sourceTable": "fact_sales",
    "sinkSchema": "dbo",
    "sinkTable": "FactSales",
    "datePartition": "SaleDate"  # Column used for incremental loads
}

print(f"\nLoad Configuration:")
print(f"  Load Type: {parameters['loadType']}")
print(f"  Source: {parameters['sourceSchema']}.{parameters['sourceTable']}")
print(f"  Sink: {parameters['sinkSchema']}.{parameters['sinkTable']}")

# ============================================================================
# STEP 3: Switch on load type (equivalent to Switch activity in pipeline)
# ============================================================================

print("\n" + "=" * 80)
print("STEP 3: PROCESSING BASED ON LOAD TYPE")
print("=" * 80)

# ============================================================================
# SCENARIO 1: FULL LOAD
# ============================================================================

if parameters['loadType'] == "full":
    print("\n" + "-" * 80)
    print("SCENARIO: FULL LOAD")
    print("-" * 80)
    
    print("""
    Full Load Steps:
    1. Truncate/Delete all data in sink table
    2. Read all data from source table
    3. Insert into sink table
    """)
    
    # ========================================================================
    # STEP 3.1A: Pre-copy script (delete existing data)
    # ========================================================================
    
    print("\nStep 1: Clean Sink Table")
    print("-" * 40)
    
    pre_copy_script = f"DELETE FROM {parameters['sinkSchema']}.{parameters['sinkTable']}"
    print(f"Executing: {pre_copy_script}")
    
    # In a real scenario:
    # spark.sql(f"DELETE FROM {parameters['sinkSchema']}.{parameters['sinkTable']}")
    print("[SIMULATED] Deleted 5,432 rows from sink table")
    
    # ========================================================================
    # STEP 3.1B: Read from source
    # ========================================================================
    
    print("\nStep 2: Read from Source Table")
    print("-" * 40)
    
    source_query = f"SELECT * FROM {parameters['sourceSchema']}.{parameters['sourceTable']}"
    print(f"Query: {source_query}")
    
    # In a real scenario:
    # df_source = spark.sql(source_query)
    print("[SIMULATED] Read 5,432 rows from source")
    print("  Columns: SaleID, CustomerID, ProductID, Quantity, Amount, SaleDate")
    
    # ========================================================================
    # STEP 3.1C: Load into sink with Copy Command
    # ========================================================================
    
    print("\nStep 3: Load into Sink Table")
    print("-" * 40)
    
    print(f"Target Table: {parameters['sinkSchema']}.{parameters['sinkTable']}")
    print(f"Write Mode: Insert (after delete)")
    print(f"Rows to Load: 5,432")
    
    # In a real pipeline, this uses COPY command for performance
    print("\n[PIPELINE USES] COPY INTO command for high-performance loading")
    print("[NOTEBOOK USES] Spark write with insert mode")
    
    # Real implementation for warehouse:
    # df_source.write.format("fabric").mode("append").option("schema", parameters['sinkSchema']).option("table", parameters['sinkTable']).save()
    
    print("\n[SIMULATED] Successfully loaded 5,432 rows")
    
    # ========================================================================
    # STEP 3.1D: Validation after load
    # ========================================================================
    
    print("\nStep 4: Validation")
    print("-" * 40)
    
    validation_query = f"SELECT COUNT(*) as row_count FROM {parameters['sinkSchema']}.{parameters['sinkTable']}"
    print(f"Query: {validation_query}")
    
    # In a real scenario:
    # validation_result = spark.sql(validation_query).collect()
    print("Result: 5,432 rows")
    print("✓ Validation passed - row counts match")

# ============================================================================
# SCENARIO 2: INCREMENTAL LOAD
# ============================================================================

elif parameters['loadType'] == "incremental":
    print("\n" + "-" * 80)
    print("SCENARIO: INCREMENTAL LOAD")
    print("-" * 80)
    
    print("""
    Incremental Load Steps:
    1. Determine the last load date
    2. Read only new/changed records from source
    3. Delete matching records from sink (if exists)
    4. Insert new records into sink
    """)
    
    print("\nStep 1: Determine Last Load Date")
    print("-" * 40)
    
    last_load_query = f"""
    SELECT MAX({parameters['datePartition']}) as last_load_date
    FROM {parameters['sinkSchema']}.{parameters['sinkTable']}
    """
    print(f"Query: {last_load_query}")
    print("[SIMULATED] Last load date: 2024-12-15")
    
    print("\nStep 2: Read Incremental Data")
    print("-" * 40)
    
    incremental_query = f"""
    SELECT * FROM {parameters['sourceSchema']}.{parameters['sourceTable']}
    WHERE {parameters['datePartition']} > '2024-12-15'
    """
    print(f"Query: {incremental_query}")
    print("[SIMULATED] Read 342 new records")
    
    print("\nStep 3: Delete Matching Records from Sink")
    print("-" * 40)
    
    delete_query = f"""
    DELETE FROM {parameters['sinkSchema']}.{parameters['sinkTable']}
    WHERE {parameters['datePartition']} > '2024-12-15'
    """
    print(f"Query: {delete_query}")
    print("[SIMULATED] Deleted 0 records (no duplicates)")
    
    print("\nStep 4: Insert New Records")
    print("-" * 40)
    
    print(f"Inserting 342 records into {parameters['sinkSchema']}.{parameters['sinkTable']}")
    print("[SIMULATED] Successfully inserted 342 rows")

# ============================================================================
# STEP 4: Error handling and logging
# ============================================================================

print("\n" + "=" * 80)
print("STEP 4: ERROR HANDLING")
print("=" * 80)

try:
    # Data quality checks
    print("\nData Quality Checks:")
    print("  ✓ Duplicate check passed")
    print("  ✓ Not null validation passed")
    print("  ✓ Foreign key constraints validated")
    print("  ✓ Data type validations passed")
    
    execution_status = "SUCCESS"
    
except Exception as e:
    print(f"  ✗ Error: {str(e)}")
    execution_status = "FAILED"

# ============================================================================
# STEP 5: Summary and metadata logging
# ============================================================================

print("\n" + "=" * 80)
print("EXECUTION SUMMARY")
print("=" * 80)

summary = {
    "PipelineStartTime": pipeline_start_time.isoformat(),
    "PipelineEndTime": datetime.utcnow().isoformat(),
    "LoadType": parameters['loadType'],
    "Source": f"{parameters['sourceSchema']}.{parameters['sourceTable']}",
    "Sink": f"{parameters['sinkSchema']}.{parameters['sinkTable']}",
    "RowsProcessed": 5432 if parameters['loadType'] == "full" else 342,
    "Status": execution_status
}

for key, value in summary.items():
    print(f"{key}: {value}")

print("=" * 80)

# ============================================================================
# COMPARISON TABLE
# ============================================================================

print("""
COMPARISON: PIPELINE vs NOTEBOOK

┌─────────────────────┬──────────────────────────────┬──────────────────────────────┐
│ Aspect              │ Pipeline Approach            │ Notebook Approach            │
├─────────────────────┼──────────────────────────────┼──────────────────────────────┤
│ Conditional Logic   │ Switch/IfCondition activities│ if/elif/else statements     │
│ Data Transfer       │ Copy Activity (optimized)    │ Spark write/DataFrame       │
│ Pre-execution       │ Pre-copy script              │ spark.sql() call            │
│ Validation          │ Post-execution validation    │ Python code in notebook     │
│ Parallel Processing │ Native support               │ Requires manual threading   │
│ Error Handling      │ Retry policies, on-fail      │ try/except blocks           │
│ Monitoring          │ Built-in Fabric monitoring   │ Custom logging required     │
│ Scheduling          │ Native triggers              │ Requires external scheduler │
│ Debugging           │ Logs viewer                  │ Print statements, breakpoints│
│ Versioning          │ Pipeline JSON                │ Python file in Git          │
└─────────────────────┴──────────────────────────────┴──────────────────────────────┘

KEY ADVANTAGES:

PIPELINES:
✓ Optimized copy operations (native COPY command)
✓ Built-in parallel processing with ForEach
✓ Native integration with Fabric monitoring
✓ Easier for non-technical users to understand
✓ Better for orchestrating multiple services
✓ Automatic retry and error handling

NOTEBOOKS:
✓ More flexible data transformations
✓ Better debugging capabilities
✓ Reusable Python code
✓ Better for exploratory analysis
✓ Easier version control (Python code)
✓ More control over execution flow
✓ Can integrate with external libraries
""")

print("\nNOTE: This notebook demonstrates the LOGIC equivalent of the pipeline.")
print("In production, pipelines are still preferred for pure data loading operations")
print("due to their optimized COPY command and native integration with Fabric.")
