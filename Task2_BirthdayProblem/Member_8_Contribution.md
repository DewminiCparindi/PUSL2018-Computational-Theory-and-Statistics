# Member 8 – Birthday Results Analysis and Visualization

## 1. Assigned Responsibilities

- Process 500 birthday trial results.
- Calculate outcome frequencies and estimated probabilities.
- Compare exact and estimated probabilities.
- Calculate absolute and percentage errors.
- Export results to Microsoft Excel.
- Generate statistical graphs.
- Test and validate the analysis functions.

## 2. Implementation

The `birthday_analysis.py` module was developed to perform statistical analysis, probability comparison, Excel export, spreadsheet formatting and graphical visualization.

The implementation reuses the exact probability function developed by Member 5.
The analysis module has been integrated with Member 6's birthday simulation engine to process 500 actual Monte Carlo simulation trials.

## 3. Generated Outputs

- birthday_simulation_results.xlsx
- frequency_chart.png
- probability_comparison.png
- birthday_threshold.png

The Excel workbook contains four worksheets:

- Simulation Results
- Frequency Analysis
- Probability Comparison
- Charts

## 4. Controlled Test Results

| Measurement | Result |
|---|---:|
| Total trials | 500 |
| Shared birthday outcomes | 260 |
| No shared birthday outcomes | 240 |
| Estimated probability | 52.00% |
| Exact probability | 50.7297% |
| Absolute error | 0.012703 |
| Percentage error | 2.5040% |

Controlled test data was used to verify the analysis functions independently of the simulation engine. These values are not actual Monte Carlo simulation results.
### 4.1 Actual Simulation Results

| Measurement | Result |
|---|---:|
| Total trials | 500 |
| Shared birthday outcomes | 261 |
| No shared birthday outcomes | 239 |
| Estimated probability | 52.20% |
| Exact probability | 50.7297% |
| Absolute error | 0.014703 |
| Percentage error | 2.8982% |

These results were obtained using Member 6's Monte Carlo simulation engine and exported to the final simulation workbook.

## 5. Unit Testing

The `test_birthday_analysis.py` file contains six unit tests.

| Test case | Status |
|---|---|
| Normal results | Passed |
| All shared birthdays | Passed |
| No shared birthdays | Passed |
| Empty results | Passed |
| Invalid results | Passed |
| Probability comparison | Passed |

Total tests: 6

Passed: 6

Failed: 0

## 6. Integration Status

The analysis and visualization functions have been successfully integrated with Member 6's simulation engine. The actual simulation workbook and relevant graphs have been regenerated using 500 simulation trials.

The theoretical threshold graph identifies 23 as the minimum group size required to exceed a 50% probability, consistent with Member 7's threshold analysis.

All six unit tests and module import checks passed successfully. The generated workbook was also verified to contain 500 valid simulation outcomes.

## 7. Technologies Used

- Python
- Pandas
- OpenPyXL
- Matplotlib
- Microsoft Excel
- Python unittest
- Git and GitHub